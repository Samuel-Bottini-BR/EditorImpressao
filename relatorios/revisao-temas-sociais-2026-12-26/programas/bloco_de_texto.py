"""Onde fica o bloco de texto em cada página editada (só lê o PDF): altura da primeira linha de texto e da última linha
(o número da página), em mm do alto, medidas na faixa do meio (20% a 80% da largura) depois de tirar os riscos compridos
(sombra da lombada ou da beirada: tinta em linha reta de mais de 12 mm, na horizontal ou na vertical), que enganam a
medida simples. Também a esquerda e a direita do bloco e o centro do número da página (que é centrado na página
impressa), para ver se a página andou de lado.

A conta mora em `bloco()`, que serve tanto para a página editada quanto para a metade do scan (pares_scan_pdf.py a
importa; não copiar a conta).
Uso: python bloco_de_texto.py <editado.pdf> <saida.csv>
"""
import sys, csv
import fitz
import numpy as np
import cv2

DPI = 100
MM = 25.4 / DPI


def tinta(pagina, clip=None, dpi=DPI, otsu=False):
    """Matriz de tinta da página, ou só do retângulo `clip` (em pontos): preto < 128 na página editada (preto e
    branco puro); `otsu=True` para o scan, que é um xerox cinza e claro (o limiar sai da própria imagem)."""
    pix = pagina.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False, clip=clip)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
    if otsu:
        _, b = cv2.threshold(a, 0, 1, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        return b.astype(np.uint8)
    return (a < 128).astype(np.uint8)


def bloco(a, mm=MM):
    """(topo, ultima_linha, esq, dir, centro_do_numero) em mm, ou None se não há texto. `a` = matriz de tinta 0/1."""
    k = max(3, int(12 / mm))
    riscos = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((1, k), np.uint8)) | \
        cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((k, 1), np.uint8))
    riscos = cv2.dilate(riscos, np.ones((5, 5), np.uint8))
    t = a & (1 - riscos)
    h, w = t.shape
    fx = t[:, int(w * .2):int(w * .8)]
    lin = np.convolve(fx.sum(1), np.ones(4), "same")
    rows = np.where(lin >= 6)[0]
    if len(rows) == 0:
        return None
    colsum = np.convolve(t[int(h * .1):int(h * .9)].sum(0), np.ones(4), "same")
    cols = np.where(colsum >= 20)[0]
    faixa = t[max(0, rows[-1] - int(3 / mm)):rows[-1] + 3, int(w * .15):int(w * .85)]
    cx = np.where(faixa.sum(0) > 0)[0]
    centro = ((cx[0] + cx[-1]) / 2 + int(w * .15)) * mm if len(cx) else None
    return (rows[0] * mm, rows[-1] * mm, cols[0] * mm if len(cols) else None,
            (w - 1 - cols[-1]) * mm if len(cols) else None, centro)


def main(pdf, saida):
    d = fitz.open(pdf)
    fm = lambda v: "" if v is None else f"{v:.1f}"
    with open(saida, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["pagina", "topo_texto", "numero_pagina", "altura_bloco", "esq_bloco", "dir_bloco",
                     "centro_do_numero"])
        for i, p in enumerate(d):
            b = bloco(tinta(p))
            if b is None:
                wr.writerow([i + 1, "", "", "", "", "", ""])
                continue
            top, bot, e, dd, c = b
            wr.writerow([i + 1, fm(top), fm(bot), fm(bot - top), fm(e), fm(dd), fm(c)])


if __name__ == "__main__":
    main(*sys.argv[1:3])
