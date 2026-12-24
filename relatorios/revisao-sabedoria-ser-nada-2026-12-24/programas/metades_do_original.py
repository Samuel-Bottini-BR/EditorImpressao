"""Acha, em cada folha do original, onde cortar as duas metades: o meio do maior vão sem tinta entre 30% e 70% da
largura (neste scan as folhas são fotos de largura variada e a lombada não fica no meio). Só lê o PDF.
Uso: python metades_do_original.py <original.pdf> <saida.csv>   (folha, corte em fração da largura, largura do vão)
"""
import sys, csv
import fitz
import numpy as np
import cv2

def corte(p):
    pix = p.get_pixmap(dpi=60, colorspace=fitz.csGRAY, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
    _, b = cv2.threshold(a, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    h, w = b.shape
    prof = (b[int(h * .1):int(h * .9)] > 0).mean(0)
    lo, hi = int(w * .3), int(w * .7)
    vazio = list(prof[lo:hi] < 0.01) + [False]
    melhor, ini = (0, w // 2), None
    for i, v in enumerate(vazio):
        if v and ini is None:
            ini = i
        if not v and ini is not None:
            if i - ini > melhor[0]:
                melhor = (i - ini, lo + (ini + i) // 2)
            ini = None
    return melhor[1] / w, melhor[0] / w

def main(pdf, saida):
    d = fitz.open(pdf)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f); wr.writerow(["folha", "corte", "vao"])
        for i, p in enumerate(d):
            c, v = corte(p); wr.writerow([i + 1, f"{c:.4f}", f"{v:.4f}"])

if __name__ == "__main__":
    main(*sys.argv[1:3])
