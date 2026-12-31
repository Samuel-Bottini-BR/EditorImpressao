"""Procura, página por página, tinta do livro que ficou FORA do PDF editado: o número da página sozinho no pé, o
cabeçalho, o fim de uma legenda, uma linha cortada (o defeito do corte de 21 e 22/12).

Uso (da pasta da cópia de trabalho):
    python relatorios/conserto-dos-livros-2026-12-26/programas/perdas.py <original.pdf> <editado.pdf> <mapa.json> <pasta-saida>
        [--so N,N,...]

`mapa.json` = a lista [[página do PDF editado, página do PDF original, metade], ...] que o próprio programa diz
(Projeto.paginas_ativas: a folha de que cada página sai e a metade: "inteira", "esquerda", "direita"), gravada pelo
pedido `m_mapa.py`. As páginas deixadas em branco de propósito vêm com metade "branco" e não se conferem.

Como acha (a 100 pontos por polegada; o programa não muda a escala da página, só endireita, corta e põe a margem):
  1. Acha ONDE a página editada está dentro da folha original: compara as duas imagens (cv2.matchTemplate) com o miolo
     da página editada (o meio do texto, sem a margem posta pelo programa). A nota (0 a 1) vai no resultado: abaixo de
     0,35 o lugar achado é duvidoso, e a página vai para a lista "olhar" de qualquer jeito.
  2. Na folha original, separa as manchas de tinta (letras, números, fios) e joga fora o que não é conteúdo: o que
     encosta na beirada da folha escaneada, as manchas grandes e cheias (sombra, borda do scanner) e os pontinhos.
  3. Cada mancha que fica perto da página (até 15 mm acima ou abaixo da página editada, que já tem 5 mm de margem;
     dos lados, só dentro dela, que já tem 10 mm de margem: mais longe seria a página vizinha) tem de aparecer no PDF
     editado no mesmo lugar: se cai fora da página editada, ou se ali o PDF está branco, é "tinta perdida".
  4. Grava uma imagem por página com perda: a folha original com a tinta perdida circulada em vermelho e a página
     editada ao lado, na mesma escala; e escreve a lista (página, onde: em cima / embaixo / esquerda / direita, tamanho).

É TRIAGEM, não veredito: a tinta perdida pode ser sujeira que parece letra, carimbo da biblioteca, o número a lápis, ou a
página vizinha. Cada página apontada se ABRE e se olha (skill conferir-testes-visuais). O que esta conta não pega: letra
que ficou mas saiu apagada pelo filtro (isso é a legibilidade de perto) e páginas em que o lugar não foi achado.

Seguro mudar: os limites em milímetros. Arriscado: diminuir a margem de busca (perde o número do pé que fica longe do
texto) ou tirar o filtro de "encosta na beirada" (a borda do scanner vira falso alarme em toda página).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

DPI = 100
MM = DPI / 25.4


def cinza(doc, n: int, dpi: int = DPI) -> np.ndarray:
    pix = doc[n - 1].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width).copy()


def tinta_do_original(g: np.ndarray) -> np.ndarray:
    """Tinta = bem mais escura que o papel em volta (o papel pode ser amarelo ou cinza)."""
    fundo = cv2.medianBlur(g, 31)
    return (g.astype(np.int16) < (fundo.astype(np.int16) * 0.72)) & (g < 170)


def tinta_do_editado(g: np.ndarray) -> np.ndarray:
    return g < 160


def achar_lugar(orig: np.ndarray, edit: np.ndarray):
    """Onde a página editada está na folha original: (matriz 2x3 editado -> original, nota).

    Primeiro a posição (cv2.matchTemplate com o miolo da página editada); depois o giro fino (cv2.findTransformECC,
    giro + deslocamento), porque o programa endireita a página: sem o giro, a 1 grau, as beiradas erram 2 a 3 mm e a
    conta acusa perda onde não há. Se o giro fino não convergir, fica só a posição (e a nota diz)."""
    te = tinta_do_editado(edit).astype(np.uint8)
    ys, xs = np.nonzero(te)
    if len(xs) < 50:
        return None
    x0, x1 = np.percentile(xs, [10, 90]).astype(int)
    y0, y1 = np.percentile(ys, [10, 90]).astype(int)
    if x1 - x0 < 20 or y1 - y0 < 20:
        return None
    modelo = cv2.GaussianBlur(255 - edit[y0:y1, x0:x1], (5, 5), 0)
    alvo = cv2.GaussianBlur(255 - orig, (5, 5), 0)
    if modelo.shape[0] >= alvo.shape[0] or modelo.shape[1] >= alvo.shape[1]:
        return None
    res = cv2.matchTemplate(alvo, modelo, cv2.TM_CCOEFF_NORMED)
    _, nota, _, (mx, my) = cv2.minMaxLoc(res)
    m = np.array([[1, 0, mx - x0], [0, 1, my - y0]], dtype=np.float32)
    try:
        e_img = cv2.GaussianBlur(255 - edit, (9, 9), 0).astype(np.float32)
        o_img = cv2.GaussianBlur(255 - orig, (9, 9), 0).astype(np.float32)
        nota_ecc, m2 = cv2.findTransformECC(e_img, o_img, m.copy(), cv2.MOTION_EUCLIDEAN,
                                           (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5), None, 5)
        desloc = np.hypot(m2[0, 2] - m[0, 2], m2[1, 2] - m[1, 2])
        giro = abs(np.degrees(np.arctan2(m2[1, 0], m2[0, 0])))
        if desloc < 15 * MM and giro < 6:
            return m2, max(float(nota), float(nota_ecc))
    except cv2.error:
        pass
    return m, float(nota)


def manchas_de_conteudo(tinta: np.ndarray):
    """As manchas de tinta que podem ser conteúdo (letra, número, fio), sem a borda do scanner e a sombra."""
    n, rot, est, _ = cv2.connectedComponentsWithStats(tinta.astype(np.uint8), connectivity=8)
    h, w = tinta.shape
    boas = []
    for i in range(1, n):
        x, y, bw, bh, area = est[i]
        if area < 12 or bh < 1.4 * MM:                  # pontinho, poeira, pingo solto (letra tem 1,5 mm ou mais)
            continue
        if bh > 9 * MM and bw > 9 * MM and area / float(bw * bh) > 0.3:   # mancha grande, não letra
            continue
        b = 4 * MM                                      # até 4 mm da beirada do scan: borda e sombra do scanner
        if x <= b or y <= b or x + bw >= w - b or y + bh >= h - b:
            continue
        if bw > 60 * MM and bh > 25 * MM:               # mancha enorme (sombra, foto inteira)
            continue
        cheia = area / float(bw * bh)
        if cheia > 0.6 and bw * bh > (8 * MM) ** 2:     # bloco preto cheio (sombra da beirada)
            continue
        if bh > 40 * MM and bw < 3 * MM:                # risca vertical comprida (lombada)
            continue
        if bh > 6 * MM and bw < 2.5 * MM and bw < 0.35 * bh:   # risco vertical fino (sombra da lombada, dobra)
            continue
        if bw > 6 * MM and bh < 1.6 * MM and bh < 0.2 * bw and cheia > 0.7:  # risco horizontal cheio (beirada)
            continue
        boas.append((x, y, bw, bh, area, i))
    return boas, rot


def sem_riscas(perdas):
    """Tira os pedaços da sombra da lombada ou da beirada: manchas estreitas umas embaixo das outras, na mesma coluna
    (até 1,5 mm), que somadas passam de 25 mm de altura. Letra perdida não faz isso; o risco partido em pedaços faz."""
    estreitas = [p for p in perdas if p["w"] < 3 * MM]
    fora = set()
    for p in estreitas:
        cx = p["x"] + p["w"] / 2
        coluna = [q for q in estreitas if abs(q["x"] + q["w"] / 2 - cx) <= 1.5 * MM]
        topo = min(q["y"] for q in coluna)
        fundo = max(q["y"] + q["h"] for q in coluna)
        if len(coluna) >= 2 and fundo - topo > 25 * MM:
            fora.update(id(q) for q in coluna)
    return [p for p in perdas if id(p) not in fora]


def conferir_pagina(orig_doc, edit_doc, pag_edit: int, pag_orig: int):
    edit = cinza(edit_doc, pag_edit)
    orig = cinza(orig_doc, pag_orig)
    lugar = achar_lugar(orig, edit)
    if lugar is None:
        return {"edit": pag_edit, "orig": pag_orig, "nota": 0.0, "perdas": [], "olhar": "lugar não achado"}, orig, edit, None
    m, nota = lugar
    inv = cv2.invertAffineTransform(m)
    eh, ew = edit.shape
    te = cv2.dilate(tinta_do_editado(edit).astype(np.uint8), np.ones((int(2.5 * MM), int(2.5 * MM)), np.uint8))
    perdas = []
    tinta_o = tinta_do_original(orig)
    manchas, rot = manchas_de_conteudo(tinta_o)
    for x, y, bw, bh, area, i in manchas:
        if bw < 3 * MM:
            # pedaço de um risco vertical (sombra da lombada partida em pedaços)? Na coluna dele, 25 mm acima e abaixo,
            # a folha original tem tinta em mais de 3/4 das linhas: risco, não letra (texto deixa o entrelinhado branco).
            a, b = int(max(0, y + bh / 2 - 25 * MM)), int(min(tinta_o.shape[0], y + bh / 2 + 25 * MM))
            col = tinta_o[a:b, max(0, int(x - 1 * MM)):int(x + bw + 1 * MM)]
            if col.size and col.any(axis=1).mean() > 0.75:
                continue
        cx, cy = x + bw / 2, y + bh / 2
        ecx = inv[0, 0] * cx + inv[0, 1] * cy + inv[0, 2]
        ecy = inv[1, 0] * cx + inv[1, 1] * cy + inv[1, 2]
        if not -15 * MM <= ecy <= eh + 15 * MM:
            continue
        # dos lados: no meio da página, só dentro dela (mais longe é a página vizinha); no alto e no pé, até 8 mm para
        # fora (o número da página no canto fica além da margem quando o corte o tirou).
        lado = 8 * MM if (ecy < eh * 0.15 or ecy > eh * 0.85) else 0
        if not -lado <= ecx <= ew + lado:
            continue
        # cada ponto da mancha, levado para a página editada: quantos caem em tinta do PDF (com folga de 2,5 mm)?
        yy, xx = np.nonzero(rot[y:y + bh, x:x + bw] == i)
        ox, oy = xx + x, yy + y
        ex_ = np.round(inv[0, 0] * ox + inv[0, 1] * oy + inv[0, 2]).astype(int)
        ey_ = np.round(inv[1, 0] * ox + inv[1, 1] * oy + inv[1, 2]).astype(int)
        ok = (ex_ >= 0) & (ex_ < ew) & (ey_ >= 0) & (ey_ < eh)
        achados = int(te[ey_[ok], ex_[ok]].sum()) if ok.any() else 0
        if achados >= 0.5 * len(xx):
            continue
        dentro = bool(ok.mean() > 0.5)
        if ecy < eh * 0.12:
            onde = "em cima"
        elif ecy > eh * 0.88:
            onde = "embaixo"
        elif ecx < ew * 0.5:
            onde = "esquerda"
        else:
            onde = "direita"
        perdas.append({"x": int(x), "y": int(y), "w": int(bw), "h": int(bh), "onde": onde,
                       "fora_da_pagina": not dentro})
    perdas = sem_riscas(perdas)
    res = {"edit": pag_edit, "orig": pag_orig, "nota": round(nota, 2), "perdas": perdas}
    if nota < 0.35:
        res["olhar"] = "lugar duvidoso"
    return res, orig, edit, m


def juntar(perdas):
    """Junta as manchas perdidas vizinhas (até 6 mm de lado, 2 mm de altura) em grupos: uma linha de cabeçalho vira um
    grupo só; o número da página, outro."""
    grupos = []
    for p in sorted(perdas, key=lambda q: (q["y"], q["x"])):
        caixa = [p["x"], p["y"], p["x"] + p["w"], p["y"] + p["h"]]
        for g in grupos:
            c = g["caixa"]
            if (caixa[0] <= c[2] + 6 * MM and caixa[2] >= c[0] - 6 * MM and
                    caixa[1] <= c[3] + 2 * MM and caixa[3] >= c[1] - 2 * MM):
                g["caixa"] = [min(c[0], caixa[0]), min(c[1], caixa[1]), max(c[2], caixa[2]), max(c[3], caixa[3])]
                g["n"] += 1
                g["onde"].add(p["onde"])
                break
        else:
            grupos.append({"caixa": caixa, "n": 1, "onde": {p["onde"]}})
    for g in grupos:
        largura = (g["caixa"][2] - g["caixa"][0]) / MM
        g["tipo"] = "linha" if g["n"] >= 4 and largura >= 15 else "pequena"
        g["onde"] = "/".join(sorted(g["onde"]))
    return grupos


_FONTE = None


def fonte(tam=16):
    global _FONTE
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", tam)
    except OSError:
        return ImageFont.load_default()


def recortes(res, orig, edit, lugar):
    """Para cada grupo perdido: o pedaço da folha original (vermelho em volta) e o MESMO pedaço do PDF editado (a
    página editada levada para o lugar da folha original; cinza = fora da página editada)."""
    oh, ow = orig.shape
    levado = cv2.warpAffine(edit, np.asarray(lugar, dtype=np.float32), (ow, oh), flags=cv2.INTER_LINEAR,
                            borderMode=cv2.BORDER_CONSTANT, borderValue=150)
    pedacos = []
    for g in res["grupos"]:
        x0, y0, x1, y1 = g["caixa"]
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        meia_l, meia_a = max(30 * MM, (x1 - x0) / 2 + 8 * MM), max(9 * MM, (y1 - y0) / 2 + 5 * MM)
        a0, b0 = int(max(0, cx - meia_l)), int(max(0, cy - meia_a))
        a1, b1 = int(min(ow, cx + meia_l)), int(min(oh, cy + meia_a))
        po = Image.fromarray(orig[b0:b1, a0:a1]).convert("RGB")
        ImageDraw.Draw(po).rectangle([x0 - a0 - 3, y0 - b0 - 3, x1 - a0 + 3, y1 - b0 + 3], outline=(220, 0, 0), width=2)
        pe = Image.fromarray(levado[b0:b1, a0:a1]).convert("RGB")
        pedacos.append((res["edit"], res["orig"], g, po, pe))
    return pedacos


def mosaicos(pedacos, pasta: Path, por_imagem=27):
    """Junta os pedaços em imagens de 3 colunas: em cada quadro, o original (esquerda) e o PDF editado (direita)."""
    feitos = []
    larg_q, alt_q = 640, 150
    for ini in range(0, len(pedacos), por_imagem):
        lote = pedacos[ini:ini + por_imagem]
        linhas = (len(lote) + 2) // 3
        tela = Image.new("RGB", (larg_q * 3, alt_q * linhas), (60, 60, 60))
        d = ImageDraw.Draw(tela)
        for k, (pe_n, po_n, g, po, pe) in enumerate(lote):
            x, y = (k % 3) * larg_q, (k // 3) * alt_q
            for j, im in enumerate((po, pe)):
                im = im.copy()
                im.thumbnail((larg_q // 2 - 8, alt_q - 26))
                tela.paste(im, (x + 4 + j * (larg_q // 2), y + 24))
            cor = (255, 120, 120) if g["tipo"] == "linha" else (255, 230, 120)
            d.text((x + 6, y + 2), f"PDF p. {pe_n} (original {po_n}) - {g['tipo']}, {g['onde']} | esq.: original, dir.: PDF",
                   fill=cor, font=fonte(15))
        destino = pasta / f"mosaico-{ini // por_imagem + 1:02d}.png"
        tela.save(destino)
        feitos.append(str(destino))
    return feitos


def main(argv: list[str]) -> int:
    orig_pdf, edit_pdf, mapa_json, pasta = argv[:4]
    so = None
    if "--so" in argv:
        so = {int(x) for x in argv[argv.index("--so") + 1].split(",")}
    mapa = json.loads(Path(mapa_json).read_text(encoding="utf-8"))
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    od, ed = fitz.open(orig_pdf), fitz.open(edit_pdf)
    if ed.page_count != len(mapa):
        print(f"ATENÇÃO: o PDF editado tem {ed.page_count} páginas e o mapa {len(mapa)}")
    resultados, pedacos = [], []
    for pag_edit, pag_orig, metade in mapa:
        if so and pag_edit not in so:
            continue
        if metade == "branco" or pag_edit > ed.page_count:
            continue
        res, o, e, lugar = conferir_pagina(od, ed, pag_edit, pag_orig)
        res["grupos"] = juntar(res["perdas"])
        resultados.append(res)
        if res["grupos"] and lugar is not None and not res.get("olhar"):
            pedacos += recortes(res, o, e, lugar)
    for r in resultados:
        for g in r["grupos"]:
            g["caixa"] = [int(v) for v in g["caixa"]]
    (pasta / "perdas.json").write_text(json.dumps(resultados, ensure_ascii=False, indent=0), encoding="utf-8")
    fortes = [r for r in resultados if any(g["tipo"] == "linha" for g in r["grupos"])]
    fracas = [r for r in resultados if r["grupos"] and r not in fortes]
    duvida = [r for r in resultados if r.get("olhar")]
    print(f"conferidas {len(resultados)} páginas; com LINHA perdida (cabeçalho, linha, legenda): {len(fortes)}; "
          f"só manchas pequenas (número da página ou sujeira: olhar): {len(fracas)}; lugar não achado: {len(duvida)}")
    print("  linha:", [(r["edit"], [g["onde"] for g in r["grupos"] if g["tipo"] == "linha"]) for r in fortes])
    print("  pequenas:", [r["edit"] for r in fracas])
    print("  lugar não achado/duvidoso:", [(r["edit"], r["nota"]) for r in duvida])
    for f in mosaicos(pedacos, pasta):
        print("  ", f)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
