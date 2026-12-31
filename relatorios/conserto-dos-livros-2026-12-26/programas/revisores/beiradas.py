"""Tinta nas quatro beiradas de cada pagina do PDF editado, com tolerancia a falhas: soma os mm com tinta na faixa
de 14 mm da esquerda e da direita e nos 16 mm de cima e de baixo. So le. Uso: beiradas.py <pdf> [minimo em mm=5]"""
import sys, fitz, numpy as np
d = fitz.open(sys.argv[1]); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 5; mm = 25.4 / 100
for i, p in enumerate(d):
    x = p.get_pixmap(dpi=100, colorspace=fitz.csGRAY)
    a = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128
    c, b = int(14 / mm), int(16 / mm)
    v = {"esq": a[:, :c].any(1).sum() * mm, "dir": a[:, -c:].any(1).sum() * mm, "alto": a[:b].any(0).sum() * mm, "pe": a[-b:].any(0).sum() * mm}
    r = [f"{k} {q:.0f}" for k, q in v.items() if q >= lim]
    if r: print(i + 1, "; ".join(r))
