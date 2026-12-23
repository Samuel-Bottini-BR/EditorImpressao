"""Recorte ampliado da mesma regiao na pagina editada e na original, lado a lado (para ver de perto
se algo foi cortado). Regioes em fracao da pagina: x0,y0,x1,y1. So le os PDFs.
Uso: recorte.py <livro> <pag_editada> <pag_original> <regiao_editada> <regiao_original> <saida.png> [altura]"""
import sys
import fitz
from livros import LIVROS
from montar import render, par
chave, ne, no, re_, ro, saida = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
alt = int(sys.argv[7]) if len(sys.argv) > 7 else 2400
de, do = fitz.open(LIVROS[chave]["editado"]), fitz.open(LIVROS[chave]["original"])
def corta(doc, n, r):
    im = render(doc, n, alt); x0, y0, x1, y1 = map(float, r.split(","))
    return im.crop((int(x0*im.width), int(y0*im.height), int(x1*im.width), int(y1*im.height)))
par(corta(de, ne, re_), corta(do, no, ro), f"EDITADO p.{ne} (ampliado)", f"ORIGINAL p.{no} (ampliado)").save(saida)
