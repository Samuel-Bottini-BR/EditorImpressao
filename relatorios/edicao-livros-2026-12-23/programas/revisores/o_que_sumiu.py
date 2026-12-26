"""O que estava no scan e nao chegou ao PDF: encaixa a pagina editada sobre a metade do scan (giro e lugar achados por pontos
em comum, SIFT) e lista cada pedaco de tinta do scan que nao tem tinta por perto no PDF. Fora da conta: a faixa da dobra
(15 mm a partir da beirada de dentro mostrada) e os 6 mm de fora. So le. Um numero de caderno no pe aparece com 1 a 3 mm.
Uso: python o_que_sumiu.py <pasta com o.pdf e e.pdf> [altura minima em mm=0.9]
Copiado do ramo revisao-problema-social-2026-12-26 (26/12); mudado só: a ligação vem do lado_a_lado.py desta pasta, começa na p. 1
e pula as em branco.
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde, livro
D = 150; MM = 25.4 / D


def cinza(p, clip=None):
    x = p.get_pixmap(dpi=D, colorspace=fitz.csGRAY, clip=clip)
    return np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w].copy()


def encaixe(ed, sc):
    s = cv2.SIFT_create(3000); k1, d1 = s.detectAndCompute(ed, None); k2, d2 = s.detectAndCompute(sc, None)
    if d1 is None or d2 is None or len(k1) < 8: return None, 0
    m = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < .75 * b.distance]
    if len(m) < 8: return None, 0
    M, ok = cv2.estimateAffinePartial2D(np.float32([k1[a.queryIdx].pt for a in m]), np.float32([k2[a.trainIdx].pt for a in m]), ransacReprojThreshold=4)
    return M, int(ok.sum()) if ok is not None else 0


def main(pasta, minimo=.9):
    o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf")
    for n in range(1, len(e) + 1):
        f, l = onde(n)
        if not f: continue
        sc = cinza(o[f - 1], metade(o[f - 1], l)); ed = cinza(e[n - 1]); h, w = sc.shape
        M, q = encaixe(ed, sc)
        if M is None or q < 15:
            print(f"p. {n}: sem encaixe ({q}); olhar"); continue
        v = cv2.warpAffine((ed < 140).astype(np.uint8), M, (w, h)); v = cv2.dilate(v, np.ones((13, 13), np.uint8))
        t = (sc < 128).astype(np.uint8); a, b = int(21 / MM), int(6 / MM)
        if l == "esq": t[:, w - a:] = 0; t[:, :b] = 0
        else: t[:, :a] = 0; t[:, w - b:] = 0
        t[v > 0] = 0
        _, _, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(t, np.ones((5, 5), np.uint8)))
        r = [(round(x * MM), round(y * MM), round((c - 4) * MM, 1), round((d - 4) * MM, 1)) for x, y, c, d, _ in st[1:] if max(c - 4, d - 4) * MM >= minimo]
        if r: print(f"p. {n} (livro {livro(n)}): sumiu em (x, y, larg, alt mm):", r[:12], f"... {len(r)}" if len(r) > 12 else "")


if __name__ == "__main__":
    main(sys.argv[1], *(float(v) for v in sys.argv[2:3]))
