"""Quanto a letra engrossou ou afinou, linha por linha: divide a tinta de cada linha do texto no PDF (na imagem de 300 pontos que está
dentro dele) pela tinta da mesma linha no scan. 1 = igual; 1,2 = um quinto mais tinta. Mostra por página o meio, a linha mais fina e a mais
grossa, e quantas linhas passam de 15% acima do meio. Só lê.
Uso: python engrossou.py <pasta com o.pdf e e.pdf> [de] [ate]
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import encaixe


def imagem(p, dpi, clip=None):
    x = p.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, clip=clip); return np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w].copy()


def nativa(d, n):
    x = fitz.Pixmap(d, d[n - 1].get_images()[0][0]); return np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w * x.n:x.n].copy()


def linhas(o, e, n):
    """[(meio da linha em mm no PDF, tinta no PDF / tinta no scan)] das linhas de texto da página n."""
    f, l = onde(n); sc = imagem(o[f - 1], 300, metade(o[f - 1], l)); ed = nativa(e, n); h, w = ed.shape
    M, q = encaixe(cv2.resize(ed, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.resize(sc, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    if M is None or q < 15: return []
    M = M.copy(); M[:, 2] *= 2
    v = cv2.warpAffine(sc, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderValue=255); k = np.linalg.norm(M[:, 0])
    b = ed < 128; xs = np.where(b.sum(0) > 0)[0]
    s = b.sum(1) > 12; r = []; i = 0
    while i < h:
        if not s[i]: i += 1; continue
        j = i
        while j < h and s[j]: j += 1
        if 18 <= j - i <= 75:
            a, c = b[i:j].sum(), (255 - v[max(0, i - 3):j + 3].astype(float)).sum() / 255
            cols = np.where(b[i:j].any(0))[0]
            c = (255 - v[max(0, i - 3):j + 3, max(0, cols[0] - 5):cols[-1] + 5].astype(float)).sum() / 255
            if c > 1500: r.append(((i + j) / 2 * 25.4 / 300, a / c))
        i = j
    return r


if __name__ == "__main__":
    p = sys.argv[1]; de, ate = (int(x) for x in (sys.argv[2:4] or (1, 201))); o, e = fitz.open(p + "/o.pdf"), fitz.open(p + "/e.pdf")
    for n in range(de, ate + 1):
        r = [x for _, x in linhas(o, e, n)]
        if len(r) < 4: print(n, "sem medida"); continue
        m = np.median(r); print(n, f"meio {m:.2f} fina {min(r):.2f} grossa {max(r):.2f} linhas {len(r)} acima de 15%: {sum(x > m * 1.15 for x in r)}")
