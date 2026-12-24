"""Onde fica o bloco de texto em cada página editada (só lê o PDF): altura da primeira linha de texto e do número da
página (a última linha), em mm do alto, medidos na faixa do meio (20% a 80% da largura) depois de tirar os riscos
compridos (sombra da lombada ou da beirada: tinta em linha reta de mais de 12 mm, na horizontal ou na vertical), que
enganam a medida simples. Também a esquerda e a direita do bloco e o centro do número da página (que é centrado na página impressa),
para ver se a página andou de lado.
Uso: python bloco_de_texto.py <editado.pdf> <saida.csv>
"""
import sys, csv
import fitz
import numpy as np
import cv2

DPI = 100
MM = 25.4 / DPI

def main(pdf, saida):
    d = fitz.open(pdf)
    k = int(12 / MM)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["pagina", "topo_texto", "numero_pagina", "altura_bloco", "esq_bloco", "dir_bloco", "centro_do_numero"])
        for i, p in enumerate(d):
            pix = p.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
            a = (np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128).astype(np.uint8)
            riscos = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((1, k), np.uint8)) | \
                     cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((k, 1), np.uint8))
            riscos = cv2.dilate(riscos, np.ones((5, 5), np.uint8))
            t = a & (1 - riscos)
            h, w = t.shape
            fx = t[:, int(w * .2):int(w * .8)]
            lin = np.convolve(fx.sum(1), np.ones(4), "same")
            rows = np.where(lin >= 6)[0]
            colsum = np.convolve(t[int(h * .1):int(h * .9)].sum(0), np.ones(4), "same")
            cols = np.where(colsum >= 20)[0]
            if len(rows) == 0:
                wr.writerow([i + 1, "", "", "", "", ""]); continue
            top, bot = rows[0] * MM, rows[-1] * MM
            # o número da página (centrado na página impressa): a faixa de 3 mm acima da última linha
            faixa = t[max(0, rows[-1] - int(3 / MM)):rows[-1] + 3, int(w * .15):int(w * .85)]
            cx = np.where(faixa.sum(0) > 0)[0]
            centro = ((cx[0] + cx[-1]) / 2 + int(w * .15)) * MM if len(cx) else None
            wr.writerow([i + 1, f"{top:.1f}", f"{bot:.1f}", f"{bot-top:.1f}",
                         f"{cols[0]*MM:.1f}" if len(cols) else "", f"{(w-1-cols[-1])*MM:.1f}" if len(cols) else "",
                         "" if centro is None else f"{centro:.1f}"])

if __name__ == "__main__":
    main(*sys.argv[1:3])
