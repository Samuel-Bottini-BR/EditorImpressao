"""Folha de miniaturas (so para comparar e achar o par; nunca no lugar de abrir cada par).
Uso: folha.py <livro> <editado|original> <saida.png> <paginas separadas por virgula> [altura]"""
import sys
import fitz
from PIL import Image, ImageDraw
from livros import LIVROS
from montar import render, fonte
chave, lado, saida, pags = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(",")]
alt = int(sys.argv[5]) if len(sys.argv) > 5 else 300
d = fitz.open(LIVROS[chave][lado])
ims = [render(d, n, alt) for n in pags]
col = 6
lin = (len(ims) + col - 1) // col
w = max(i.width for i in ims) + 10
tela = Image.new("RGB", (col * w + 10, lin * (alt + 30) + 10), (128, 128, 128))
dr = ImageDraw.Draw(tela)
for k, (n, im) in enumerate(zip(pags, ims)):
    x, y = 10 + (k % col) * w, 10 + (k // col) * (alt + 30)
    tela.paste(im, (x, y + 24)); dr.text((x, y), f"{lado} p.{n}", fill=(255, 255, 0), font=fonte(18))
tela.save(saida)
