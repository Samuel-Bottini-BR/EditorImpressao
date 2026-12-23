"""Conferente (22/12/2026): para cada pagina de A, a pagina de B na mesma posicao e parecida? (imagem pequena em
cinza, 64x48, B girada 0/90/180/270 graus, correlacao). Pagina com correlacao baixa: procura a melhor em B.
So le. Uso: python parecidas.py A B"""
import sys, numpy as np, pymupdf
from PIL import Image
from ficha import caminhos
c = caminhos()
def mini(p, giro=0):
    pix = p.get_pixmap(dpi=30, colorspace=pymupdf.csGRAY)
    im = Image.frombytes("L", (pix.width, pix.height), pix.samples).rotate(giro, expand=True).resize((64, 48))
    a = np.asarray(im, float); a -= a.mean(); n = np.linalg.norm(a)
    return a / n if n else a
A, B = (pymupdf.open(c[x]) for x in sys.argv[1:3])
ma = [mini(p) for p in A]
melhor = None
for g in (0, 90, 180, 270):
    mb = [mini(p, g) for p in B]
    s = np.mean([float((x * y).sum()) for x, y in zip(ma[:20], mb[:20])])
    if melhor is None or s > melhor[0]:
        melhor = (s, g, mb)
s, g, mb = melhor
print(f"{sys.argv[1]} x {sys.argv[2]}: giro {g}")
baixas = []
for i, x in enumerate(ma):
    r = float((x * mb[i]).sum()) if i < len(mb) else 0
    if r < 0.6:
        j = int(np.argmax([float((x * y).sum()) for y in mb]))
        baixas.append((i + 1, round(r, 2), j + 1))
print("posicoes com correlacao baixa (pag A, corr, melhor pag B):", baixas)
