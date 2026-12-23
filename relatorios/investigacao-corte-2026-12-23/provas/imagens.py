"""As imagens da investigação do corte, no modelo do girar (CLAUDE.md §10).

Uso: python provas/imagens.py versos|marxismo

Para cada página do conferente, uma imagem com três faixas lado a lado, todas
na mesma altura:
  - azul    "O SCAN": a página reta (onde o programa corta), com a caixa que o
            ScanTailor achou (laranja, tracejada) e o corte que o programa fez
            (azul); o que ficou de fora circulado em vermelho;
  - laranja "O CORTE FEITO AGORA, NA CÓPIA": o pedaço que o corte pega;
  - verde   "A PÁGINA EDITADA EM 22/12": a mesma página do PDF que está em
            D:\\Livros para imprimir (lida na cópia rascunho_corte/livros/).
E uma imagem-resumo por livro com o pedaço de cada página onde está o que
sumiu (o pé ou o alto), scan e editada lado a lado.

Lê provas/refazer-<livro>.json e as páginas retas que refazer.py guardou.
Grava em provas/<livro>-pNNN.png e provas/<livro>-resumo.png.
"""

from __future__ import annotations

import json
import sys

import comum

import cv2  # noqa: E402
import fitz  # noqa: E402
import numpy as np  # noqa: E402

AZUL = (200, 110, 30)
LARANJA = (0, 140, 255)
VERDE = (60, 160, 40)
VERMELHO = (0, 0, 230)
ALTURA = 1000


def _texto(img, texto, xy, escala=0.9, cor=(0, 0, 0), grossura=2):
    cv2.putText(img, texto, xy, cv2.FONT_HERSHEY_SIMPLEX, escala, cor, grossura, cv2.LINE_AA)


def _faixa(img, titulo, cor, legenda):
    """Põe um título colorido em cima e uma linha de legenda."""
    h, w = img.shape[:2]
    topo = np.full((110, w, 3), 255, np.uint8)
    cv2.rectangle(topo, (0, 0), (w, 52), cor, -1)
    _texto(topo, titulo, (12, 37), 0.95, (255, 255, 255), 2)
    _texto(topo, legenda, (12, 92), 0.62, (0, 0, 0), 1)
    return np.vstack([topo, img])


def _tracejado(img, a, b, cor, g=3, passo=18):
    x0, y0 = a
    x1, y1 = b
    for (p, q) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        n = max(1, int(np.hypot(q[0] - p[0], q[1] - p[1]) // passo))
        for i in range(0, n, 2):
            s = (int(p[0] + (q[0] - p[0]) * i / n), int(p[1] + (q[1] - p[1]) * i / n))
            e = (int(p[0] + (q[0] - p[0]) * min(n, i + 1) / n), int(p[1] + (q[1] - p[1]) * min(n, i + 1) / n))
            cv2.line(img, s, e, cor, g)


def pagina_editada(livro, numero, altura=ALTURA):
    nome = "MFS-010-editado.pdf" if livro == "versos" else "MFS-006-editado.pdf"
    doc = fitz.open(str(comum.LIVROS / nome))
    pg = doc[numero - 1]
    z = altura / pg.rect.height
    pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False)
    img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR) if pix.n == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    doc.close()
    return img


def perdida(livro: str, p: dict, reta) -> list:
    """As manchas de tinta (comum.tinta_fora) que não chegam à página que sai
    (fora do corte ou pintadas), só na faixa do que sumiu: os 15% de baixo
    (número da página) ou os 15% de cima (cabeçalho)."""
    h, w = reta.shape[:2]
    sai = list(p["corte"])
    if p.get("area_que_fica"):
        a = p["area_que_fica"]
        sai = [max(sai[0], a[0] * w), max(sai[1], a[1] * h), min(sai[2], a[2] * w), min(sai[3], a[3] * h)]
    fora = comum.tinta_fora(reta, sai, 25.4 / 300)
    if livro == "versos":
        fora = [t for t in fora if (t[1] + t[3]) / 2 > 0.85 * h]
    else:
        # só "na coluna" do texto (o meio da mancha entre a esquerda e a
        # direita da caixa do ScanTailor, com 5 mm de folga): a sombra preta da
        # beirada, que a borda preta pinta de propósito, não conta
        x0, _y0, x1, _y1 = p["st_crua"]
        folga = 5 / (25.4 / 300)
        fora = [t for t in fora if (t[1] + t[3]) / 2 < 0.15 * h
                and x0 - folga <= (t[0] + t[2]) / 2 <= x1 + folga]
    if not fora:
        return []
    # um contorno só em volta de tudo o que sumiu
    return [(min(t[0] for t in fora), min(t[1] for t in fora), max(t[2] for t in fora),
             max(t[3] for t in fora), True)]


def montar(livro: str, p: dict) -> np.ndarray:
    n = p["numero"]
    reta = cv2.imread(str(comum.RASCUNHO / "retas" / livro / f"p{n:03d}.png"), cv2.IMREAD_GRAYSCALE)
    h, w = reta.shape
    z = ALTURA / h
    scan = cv2.cvtColor(cv2.resize(reta, (int(w * z), ALTURA), interpolation=cv2.INTER_AREA), cv2.COLOR_GRAY2BGR)
    if p.get("limite"):
        lx0, ly0, lx1, ly1 = (v * z for v in p["limite"])
        _tracejado(scan, (int(lx0), int(ly0)), (int(lx1), int(ly1)), (150, 150, 150), 2, 10)
    if p.get("st_crua"):
        x0, y0, x1, y1 = (v * z for v in p["st_crua"])
        _tracejado(scan, (int(x0), int(y0)), (int(x1), int(y1)), LARANJA, 3)
    x0, y0, x1, y1 = (v * z for v in p["corte"])
    cv2.rectangle(scan, (int(x0), int(y0)), (int(x1), int(y1)), AZUL, 3)
    for t in perdida(livro, p, reta):
        a0, b0, a1, b1 = (v * z for v in t[:4])
        cx, cy = int((a0 + a1) / 2), int((b0 + b1) / 2)
        cv2.ellipse(scan, (cx, cy), (int((a1 - a0) * 0.75 + 16), int((b1 - b0) * 0.75 + 16)), 0, 0, 360, VERMELHO, 3)
    if p.get("area_que_fica"):
        # item 2.14: fora deste retângulo o programa pinta de branco
        a0, b0, a1, b1 = p["area_que_fica"]
        cv2.rectangle(scan, (int(a0 * w * z), int(b0 * h * z)), (int(a1 * w * z), int(b1 * h * z)), (200, 0, 200), 2)
    # a página como o programa a faz agora (renderizar_pagina, a função do PDF)
    pronta = cv2.imread(str(comum.RASCUNHO / "retas" / livro / f"p{n:03d}-saida.png"))
    zz = ALTURA / pronta.shape[0]
    cortada = cv2.resize(pronta, (int(pronta.shape[1] * zz), ALTURA), interpolation=cv2.INTER_AREA)
    editada = pagina_editada(livro, n)
    sumiu = "o número da página" if livro == "versos" else "o cabeçalho"
    leg1 = ("laranja: o que o ScanTailor achou; azul: o corte" if not p.get("area_que_fica")
            else "laranja: ScanTailor; azul: o corte; roxo: fora dele, pinta de branco")
    f1 = _faixa(scan, "O SCAN", AZUL, leg1)
    f2 = _faixa(cortada, "A PAGINA FEITA AGORA, NA COPIA", LARANJA, "o programa, com as opções da edição")
    f3 = _faixa(editada, "A PAGINA EDITADA EM 22/12", VERDE, "o PDF em Livros para imprimir")
    sep = np.full((f1.shape[0], 24, 3), 255, np.uint8)
    corpo = np.hstack([f1, sep, f2, sep, f3])
    nome = "Comentario aos Versos Aureos" if livro == "versos" else "Analise dialectica do marxismo"
    topo = np.full((70, corpo.shape[1], 3), 255, np.uint8)
    _texto(topo, f"{nome}, pagina {n}: o vermelho e {sumiu}, que sumiu"
           .replace("ú", "u").replace("ç", "c").replace("é", "e"), (12, 45), 0.9, (0, 0, 0), 2)
    return np.vstack([topo, corpo])


def resumo(livro: str, dados: dict) -> np.ndarray:
    """O pedaço onde está o que sumiu (pé ou alto), scan e editada, uma linha
    por página."""
    linhas = []
    for n_txt, p in dados["paginas"].items():
        n = int(n_txt)
        reta = cv2.imread(str(comum.RASCUNHO / "retas" / livro / f"p{n:03d}.png"), cv2.IMREAD_GRAYSCALE)
        h, w = reta.shape
        if livro == "versos":
            a, b = int(0.78 * h), h
        else:
            a, b = 0, int(0.2 * h)
        tira = cv2.cvtColor(reta[a:b], cv2.COLOR_GRAY2BGR)
        x0, y0, x1, y1 = p["corte"]
        cv2.rectangle(tira, (int(x0), int(y0 - a)), (int(x1), int(y1 - a)), AZUL, 8)
        if p.get("area_que_fica"):
            q = p["area_que_fica"]
            cv2.rectangle(tira, (int(q[0] * w), int(q[1] * h - a)), (int(q[2] * w), int(q[3] * h - a)),
                          (200, 0, 200), 6)
        for t in perdida(livro, p, reta):
            a0, b0, a1, b1 = t[:4]
            cv2.ellipse(tira, (int((a0 + a1) / 2), int((b0 + b1) / 2 - a)),
                        (int((a1 - a0) * 0.75 + 45), int((b1 - b0) * 0.75 + 45)), 0, 0, 360, VERMELHO, 8)
        tira = cv2.resize(tira, (900, int(tira.shape[0] * 900 / w)), interpolation=cv2.INTER_AREA)
        ed = pagina_editada(livro, n, altura=2000)
        eh = ed.shape[0]
        ed = ed[int(0.78 * eh):] if livro == "versos" else ed[:int(0.2 * eh)]
        ed = cv2.resize(ed, (int(ed.shape[1] * tira.shape[0] / ed.shape[0]), tira.shape[0]))
        rot = np.full((tira.shape[0], 150, 3), 255, np.uint8)
        _texto(rot, f"p. {n}", (10, tira.shape[0] // 2 + 10), 1.0, (0, 0, 0), 2)
        sep = np.full((tira.shape[0], 20, 3), 255, np.uint8)
        linha = np.hstack([rot, tira, sep, ed])
        linhas.append(linha)
        linhas.append(np.full((14, linha.shape[1], 3), 255, np.uint8))
    largura = max(l.shape[1] for l in linhas)
    linhas = [np.hstack([l, np.full((l.shape[0], largura - l.shape[1], 3), 255, np.uint8)]) for l in linhas]
    corpo = np.vstack(linhas)
    topo = np.full((120, largura, 3), 255, np.uint8)
    cv2.rectangle(topo, (150, 60), (1050, 112), AZUL, -1)
    _texto(topo, "O SCAN (azul: o corte)" if livro == "versos" else "O SCAN (azul: corte; roxo: fora, pinta)",
           (160, 97), 0.8, (255, 255, 255), 2)
    cv2.rectangle(topo, (1070, 60), (largura - 5, 112), VERDE, -1)
    _texto(topo, "A PAGINA EDITADA EM 22/12", (1080, 97), 0.85, (255, 255, 255), 2)
    titulo = ("Versos Aureos: o pe das 10 paginas (vermelho: o numero que sumiu)" if livro == "versos"
              else "Analise dialectica: o alto das 6 paginas (vermelho: o cabecalho que sumiu, pintado de branco)")
    _texto(topo, titulo, (10, 40), 0.95, (0, 0, 0), 2)
    return np.vstack([topo, corpo])


if __name__ == "__main__":
    livro = sys.argv[1]
    dados = json.loads((comum.PROVAS / f"refazer-{livro}.json").read_text(encoding="utf-8"))
    for n_txt, p in dados["paginas"].items():
        img = montar(livro, p)
        cv2.imwrite(str(comum.PROVAS / f"{livro}-p{int(n_txt):03d}.png"), img)
    cv2.imwrite(str(comum.PROVAS / f"{livro}-resumo.png"), resumo(livro, dados))
    print("ok")
