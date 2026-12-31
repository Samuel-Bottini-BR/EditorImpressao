"""Quantos graus o texto de cada pagina do PDF ficou torto: gira a pagina de 0,1 em 0,1 grau e fica com o giro em que as linhas de texto
se separam melhor do branco (soma dos quadrados da diferenca entre fileiras vizinhas). So le. Uso: torta.py <pdf> [graus minimos=0.4]"""
import sys
import cv2, fitz, numpy as np
d = fitz.open(sys.argv[1]); lim = float(sys.argv[2]) if len(sys.argv) > 2 else .4
for i, p in enumerate(d):
    x = p.get_pixmap(dpi=100, colorspace=fitz.csGRAY); g = (np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128).astype(np.float32)
    if g.sum() < 1500: continue
    h, w = g.shape; n = []
    for a in np.arange(-2.5, 2.51, .1):
        r = cv2.warpAffine(g, cv2.getRotationMatrix2D((w / 2, h / 2), float(a), 1), (w, h)).sum(1); n.append((float((np.diff(r) ** 2).sum()), round(float(a), 1)))
    a = max(n)[1]
    if abs(a) >= lim: print(f"p. {i + 1}: {a:+.1f} grau")
