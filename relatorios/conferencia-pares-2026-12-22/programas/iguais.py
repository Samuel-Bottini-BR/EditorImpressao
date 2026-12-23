"""Conferente (22/12/2026): as imagens das paginas de dois arquivos sao iguais ponto por ponto? (pagina pequena,
72 pontos por polegada, cinza). So le. Uso: python iguais.py A B"""
import sys, hashlib, pymupdf
from ficha import caminhos
c = caminhos()
def h(d):
    return [hashlib.md5(p.get_pixmap(dpi=40, colorspace=pymupdf.csGRAY).samples).hexdigest() for p in d]
a, b = (h(pymupdf.open(c[x])) for x in sys.argv[1:3])
dif = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
print(sys.argv[1], len(a), sys.argv[2], len(b), "paginas diferentes:", dif[:30], len(dif))
