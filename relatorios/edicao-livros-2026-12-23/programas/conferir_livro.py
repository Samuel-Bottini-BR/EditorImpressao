"""Confere de uma vez um PDF de duas páginas por folha que o programa gerou, com o que os revisores de 24 e 26/12 acharam
e quem editou tinha deixado passar. Mede TODAS as páginas e monta as imagens que eu abro.

Uso: python conferir_livro.py <livro, nome curto> <nome> [variante, de fábrica conteudo] [--so-medidas] [--pdf=<caminho>]
(o livro em `livros/`, o PDF em `pdfs/<nome>-<variante>.pdf`, o mapa em `mapas/<nome>-<variante>.json`; lugares.py)

O que mede, e de que erro veio:
  1. páginas, tamanhos (cada página fora do tamanho comum, com o número) e papel cinza — "página em branco menor", p. 59
     da Análise II.
  2. RESTOS: tinta fora do texto que parece sombra ou borda (comprida ou cheia), em pé ou DEITADA, inteira ou falhada,
     com o lado e o tamanho — a faixa deitada no pé (52 páginas) e o risco fora da lista (39 páginas) da Análise.
  3. ALTURA: nas duas páginas da mesma folha, quanto uma subiu em relação à outra comparado com o scan; e a distância do
     texto até a dobra — "as duas páginas de frente em alturas diferentes", "texto perto demais da dobra".
  4. o branco de cima e do pé no livro inteiro — "o texto mais para o pé" (Filosofia da crise).
  5. PERDAS: tinta do livro que não chegou ao PDF (as contas de perdas.py, importadas).
Imagens em `conf/<nome>-<variante>/`: folha-NN.png (o PDF inteiro, de duas em duas páginas de frente, os restos
circulados em vermelho), perdas-NN.png (original | PDF). As medidas de cada página em medidas.json.
É triagem: o veredito é de olho, abrindo as imagens. Só lê os PDFs.
Seguro mudar: os limites. Arriscado: aumentar o tamanho mínimo do resto (o risco falhado some da lista).
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import perdas as PD
from lugares import CONF, LIVROS, MAPAS, PDFS

MM = PD.MM   # as mesmas 100 dpi do perdas.py


def texto_e_restos(g: np.ndarray):
    """(caixa do texto x0,y0,x1,y1 ou None, restos [(x, y, w, h, onde)]) de uma página do PDF editado."""
    tinta = (g < 170).astype(np.uint8)
    n, rot, est, _ = cv2.connectedComponentsWithStats(tinta, connectivity=8)
    serve = np.zeros(n, dtype=np.uint8)
    for i in range(1, n):
        x, y, w, h, a = est[i]
        if 1.0 * MM <= h <= 8 * MM and w <= 14 * MM and a / (w * h) < 0.85 and not (h > 3.5 * MM and w < 0.25 * h):
            serve[i] = 1
    letras = serve[rot]
    linhas = cv2.dilate(letras, np.ones((max(1, int(1.2 * MM)), int(5 * MM)), np.uint8))
    nl, rl, el, _ = cv2.connectedComponentsWithStats(linhas, connectivity=8)
    e_texto = np.zeros(nl, dtype=np.uint8)
    for i in range(1, nl):
        x, y, w, h, a = el[i]
        if w >= 16 * MM or (h <= 6 * MM and 6 * MM <= w):       # linha de texto, ou número da página sozinho
            e_texto[i] = 1
    largos = [el[i] for i in range(1, nl) if e_texto[i] and el[i][2] >= 16 * MM]
    caixa = None
    if largos:
        caixa = (min(b[0] for b in largos) + int(2.5 * MM), min(b[1] for b in largos),
                 max(b[0] + b[2] for b in largos) - int(2.5 * MM), max(b[1] + b[3] for b in largos))
    mascara = e_texto[rl]
    sobra = ((tinta == 1) & (mascara == 0)).astype(np.uint8)
    # manchas que atravessam uma linha de texto (borda grudada) também contam: as compridas ou cheias, inteiras
    for i in range(1, n):
        x, y, w, h, a = est[i]
        if (h > 12 * MM and w < 6 * MM) or (w > 25 * MM and h < 8 * MM and a / (w * h) > 0.4):
            sobra[rot == i] = 1
    junta = cv2.dilate(sobra, np.ones((int(2.5 * MM), int(2.5 * MM)), np.uint8))
    nr, rr, er, _ = cv2.connectedComponentsWithStats(junta, connectivity=8)
    H, W = g.shape
    restos = []
    for i in range(1, nr):
        x, y, w, h, _a = er[i]
        w2, h2 = w - 2.5 * MM, h - 2.5 * MM
        pontos = int(sobra[y:y + h, x:x + w][rr[y:y + h, x:x + w] == i].sum())
        if max(w2, h2) < 8 * MM or pontos < 0.6 * MM * MM * 3:
            continue
        cx, cy = x + w / 2, y + h / 2
        if caixa and caixa[0] < cx < caixa[2] and caixa[1] < cy < caixa[3]:
            onde = "dentro"
        elif w2 >= h2:
            onde = "deitado em cima" if cy < H / 2 else "deitado no pé"
        else:
            onde = "em pé à esquerda" if cx < W / 2 else "em pé à direita"
        restos.append((int(x), int(y), int(w), int(h), onde))
    return (tuple(int(v) for v in caixa) if caixa else None), restos


def mm(v: float) -> float:
    return round(v / MM, 1)


def main(argv: list[str]) -> int:
    pos = [a for a in argv if not a.startswith("--")]
    livro, nome = pos[0], pos[1]
    variante = pos[2] if len(pos) > 2 else "conteudo"
    pdf = PDFS / f"{nome}-{variante}.pdf"
    for a in argv:
        if a.startswith("--pdf="):
            pdf = Path(a[6:])
    mapa = json.loads((MAPAS / f"{nome}-{variante}.json").read_text(encoding="utf-8"))
    pasta = CONF / f"{nome}-{variante}"
    pasta.mkdir(parents=True, exist_ok=True)
    od, ed = fitz.open(LIVROS / f"{livro}.pdf"), fitz.open(pdf)
    print(f"{pdf.name}: {ed.page_count} páginas (o mapa diz {len(mapa)}: {'CERTO' if ed.page_count == len(mapa) else 'DIFERENTE'})")
    tam, dados, pedacos, resultados, minis = {}, [], [], [], []
    for pag, folha, metade in mapa:
        r = ed[pag - 1].rect
        t = (round(r.width / 72 * 2.54, 1), round(r.height / 72 * 2.54, 1))
        tam.setdefault(t, []).append(pag)
        g = PD.cinza(ed, pag)
        caixa, restos = texto_e_restos(g)
        d = {"pag": pag, "folha": folha, "metade": metade, "tam": t, "caixa": caixa, "restos": restos,
             "cinza": bool(np.median(g[g >= np.percentile(g, 60)]) < 229)}
        if metade != "branco" and "--so-medidas" not in argv:
            res, o, e, lugar = PD.conferir_pagina(od, ed, pag, folha)
            res["grupos"] = PD.juntar(res["perdas"])
            resultados.append(res)
            if res["grupos"] and lugar is not None and not res.get("olhar"):
                pedacos += PD.recortes(res, o, e, lugar)
            if lugar is not None and res["nota"] >= 0.5:
                # onde o meio da página do PDF cai na folha do scan: quanto a página subiu ou desceu
                h, w = g.shape
                d["sobe"] = float(lugar[1, 0] * w / 2 + lugar[1, 1] * h / 2 + lugar[1, 2] - h / 2)
                d["nota"] = res["nota"]
        dados.append(d)
        minis.append((d, g))
    comum = max(tam, key=lambda k: len(tam[k]))
    print(f"tamanho comum {comum[0]} x {comum[1]} cm ({len(tam[comum])}); fora dele:",
          {f"{k[0]}x{k[1]}": v for k, v in tam.items() if k != comum} or "nenhuma")
    print("papel cinza ou escuro:", [d["pag"] for d in dados if d["cinza"]] or "nenhuma")
    por_lado: dict[str, list[str]] = {}
    for d in dados:
        for x, y, w, h, onde in d["restos"]:
            comp = max(w, h) / MM / 10
            if onde == "dentro" and comp < 3:      # fio, chave ou letra grande do próprio livro
                continue
            por_lado.setdefault(onde, []).append(f"{d['pag']} ({comp:.1f} cm)")
    for onde, l in sorted(por_lado.items()):
        print(f"restos {onde}: {len(l)}: {', '.join(l)}")
    # altura: as duas metades da mesma folha
    folhas: dict[int, dict] = {}
    for d in dados:
        if "sobe" in d:
            folhas.setdefault(d["folha"], {})[d["metade"]] = d
    desenc = []
    for f, m in sorted(folhas.items()):
        if "esquerda" in m and "direita" in m:
            dif = (m["esquerda"]["sobe"] - m["direita"]["sobe"]) / MM
            e, d_ = m["esquerda"]["caixa"], m["direita"]["caixa"]
            # as duas contas têm de concordar: o lugar no scan erra uma linha às vezes (7 falsos alarmes no Filosofia da
            # crise, com os dois cabeçalhos na mesma altura)
            if abs(dif) >= 2 and e and d_ and abs(e[1] - d_[1]) >= 2 * MM:
                desenc.append((m["esquerda"]["pag"], m["direita"]["pag"], round(dif, 1)))
    print(f"alturas: {len(desenc)} de {sum(1 for m in folhas.values() if len(m) == 2)} pares saíram 2 mm ou mais fora do scan"
          f" (+ = a da esquerda mais alta):", desenc)
    # qual das duas saiu do lugar: a que mais se afasta do comum do livro (a página curta, de fim de capítulo, que o "seguindo o
    # conteúdo" centraliza 2 cm para baixo; O homem perante o infinito, 26/12). Pronto para o `rodar.py justo`.
    meio_ = float(np.median([d["sobe"] for d in dados if "sobe" in d])) if any("sobe" in d for d in dados) else 0.0
    porpag = {d["pag"]: d for d in dados}
    print("fora do lugar (para acertar à mão):", ",".join(str(max((e, d_), key=lambda q: abs(porpag[q]["sobe"] - meio_)))
                                                         for e, d_, dif in desenc if abs(dif) >= 3) or "nenhuma")
    cheias = [d for d in dados if d["caixa"] and d["caixa"][3] - d["caixa"][1] > 0.6 * minis[0][1].shape[0]]
    if cheias:
        alt = {d["pag"]: d["tam"][1] * 10 for d in cheias}
        print("páginas cheias (%d): branco em cima %.0f mm, no pé %.0f mm (medianas)" % (
            len(cheias), np.median([mm(d["caixa"][1]) for d in cheias]),
            np.median([alt[d["pag"]] - mm(d["caixa"][3]) for d in cheias])))
        # a dobra: à esquerda nas páginas ímpares (da frente), à direita nas pares
        dobra = {d["pag"]: (mm(d["caixa"][0]) if d["pag"] % 2 else round(d["tam"][0] * 10 - mm(d["caixa"][2]), 1)) for d in cheias}
        med = float(np.median(list(dobra.values())))
        print(f"texto até a dobra: mediana {med:.0f} mm; 6 mm ou mais fora dela:",
              {p: round(float(v)) for p, v in dobra.items() if abs(v - med) >= 6} or "nenhuma")
    if resultados:
        fortes = [r["edit"] for r in resultados if any(g["tipo"] == "linha" for g in r["grupos"])]
        # mancha pequena fora da página, em cima ou embaixo: pode ser o número da página que o corte tirou
        num = [r["edit"] for r in resultados if r["edit"] not in fortes and any(
            p["fora_da_pagina"] and p["onde"] in ("em cima", "embaixo") for p in r["perdas"])]
        print("perdas: linha:", fortes, "; mancha fora da página, em cima ou embaixo:", num, "; outras manchas:",
              sum(1 for r in resultados if r["grupos"] and r["edit"] not in fortes and r["edit"] not in num), "páginas; lugar não achado:", [r["edit"] for r in resultados if r.get("olhar")])
        abrir = set(fortes) | set(num)
        for f in PD.mosaicos([q for q in pedacos if q[0] in abrir], pasta):
            print("  ", f)
    (pasta / "medidas.json").write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
    # o PDF inteiro, em pares de frente (par à esquerda, ímpar à direita), os restos circulados
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 15)
    larg, col, lin = 215, 10, 4
    escala = larg / max(g.shape[1] for _, g in minis)
    alt = int(max(g.shape[0] for _, g in minis) * escala) + 20
    quadros = [None] + minis   # a p. 1 fica à direita
    por = col * lin
    for ini in range(0, len(quadros), por):
        tela = Image.new("RGB", (col * (larg + 4), lin * (alt + 4)), (70, 70, 70))
        dr = ImageDraw.Draw(tela)
        for k, q in enumerate(quadros[ini:ini + por]):
            if q is None:
                continue
            d, g = q
            x, y = (k % col) * (larg + 4) + (3 if k % 2 == 0 else 0), (k // col) * (alt + 4)
            im = Image.fromarray(g)
            im = im.resize((int(im.width * escala), int(im.height * escala)), Image.LANCZOS).convert("RGB")
            tela.paste(im, (x, y + 18))
            dr.text((x + 2, y + 1), f"{d['pag']}" + (" (branco)" if d["metade"] == "branco" else ""), fill=(255, 230, 120), font=fonte)
            for rx, ry, rw, rh, onde in d["restos"]:
                if onde != "dentro":
                    dr.rectangle([x + rx * escala - 2, y + 18 + ry * escala - 2, x + (rx + rw) * escala + 2, y + 18 + (ry + rh) * escala + 2],
                                 outline=(230, 0, 0), width=2)
        dest = pasta / f"folha-{ini // por + 1:02d}.png"
        tela.save(dest)
        print("  ", dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
