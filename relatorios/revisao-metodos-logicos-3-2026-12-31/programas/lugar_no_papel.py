"""Onde o texto de cada pagina ficou no papel do PDF: borda esquerda e direita do texto, altura da primeira e da ultima linha
(em mm a partir da beirada da pagina). Mede no PDF pronto, nao contra o scan: o papel anda de uma foto para outra.
Uma linha de texto e uma mancha com 15 mm ou mais de largura e altura de letra (1 a 6 mm), depois de juntar as letras vizinhas;
o numero da pagina, estreito, entra pela borda. So le. Uso: python lugar_no_papel.py <pasta com e.pdf>  -> grava lugar_papel.csv
"""
import sys, csv
import cv2, fitz, numpy as np
D = 150; MM = 25.4 / D


def linhas(g):
    t = (g < 128).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(t)
    bom = (st[:, 3] * MM > .9) & (st[:, 3] * MM < 6) & (st[:, 2] * MM < 8); bom[0] = False
    t = bom[lab].astype(np.uint8)
    j = cv2.morphologyEx(t, cv2.MORPH_CLOSE, np.ones((1, int(6 / MM)), np.uint8))
    _, _, st, _ = cv2.connectedComponentsWithStats(j)
    return [(x * MM, y * MM, (x + w) * MM, (y + h) * MM) for x, y, w, h, _ in st[1:] if w * MM > 9 and h * MM > 1.2]


def main(pasta):
    e = fitz.open(f"{pasta}/e.pdf"); r = []
    for n in range(1, len(e) + 1):
        x = e[n - 1].get_pixmap(dpi=D, colorspace=fitz.csGRAY)
        g = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w]
        l = linhas(g)
        if not l: continue
        r.append([n] + [round(v, 1) for v in (min(a[0] for a in l), max(a[2] for a in l), min(a[1] for a in l), max(a[3] for a in l))] + [len(l)])
    csv.writer(open(f"{pasta}/lugar_papel.csv", "w", newline="")).writerows([["p", "esq", "dir", "alto", "pe", "linhas"]] + r)
    a = np.array(r, float)
    for par, nome in ((0, "pares"), (1, "impares")):
        b = a[a[:, 0] % 2 == par]; m = np.median(b[:, 1:5], 0); print(nome, "mediana esq/dir/alto/pe", m)
        for q in b:
            d = q[1:5] - m
            if abs(d[:3]).max() >= 3 or abs(d[3]) >= 3: print(int(q[0]), "esq %+.1f dir %+.1f alto %+.1f pe %+.1f" % tuple(d))


if __name__ == "__main__": main(sys.argv[1])
