"""O print de uma folha que o Dividir (o do ScanTailor) cortou no lugar errado (defeito do programa, continuação 5, 31/12): a folha
do livro com a linha do programa (laranja) e a linha acertada à mão (verde), no modelo do girar.
Uso: python print_divisao.py <livro.pdf> <saida.png> "<título>" <folha>:<linha do programa>:<linha certa> [...]
     as linhas em fração da largura da folha (0 a 1). Só lê o PDF."""
import sys

import fitz
from PIL import Image, ImageDraw, ImageFont

F = lambda t: ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", t)
livro, saida, titulo = sys.argv[1:4]
doc = fitz.open(livro)
W, faixas = 760, []
for s in sys.argv[4:]:
    n, errada, certa = s.split(":")
    p = doc[int(n) - 1]
    z = W / p.rect.width
    x = p.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB, alpha=False)
    folha = Image.frombytes("RGB", (x.width, x.height), x.samples)
    linha = Image.new("RGB", (2 * W + 20, folha.height + 46), "white")
    for k, (v, cor, texto) in enumerate(((errada, "#d9730d", f"Folha {n}: onde o programa dividiu"), (certa, "#2e7d32", f"Folha {n}: onde eu acertei à mão"))):
        im = folha.copy()
        ImageDraw.Draw(im).line([(float(v) * W, 0), (float(v) * W, im.height)], fill=cor, width=6)
        d = ImageDraw.Draw(linha)
        d.rectangle([k * (W + 20), 0, k * (W + 20) + W, 42], fill=cor)
        d.text((k * (W + 20) + 10, 8), texto, fill="white", font=F(24))
        linha.paste(im, (k * (W + 20), 46))
    faixas.append(linha)
fim = Image.new("RGB", (2 * W + 20, 50 + sum(f.height + 16 for f in faixas)), "white")
ImageDraw.Draw(fim).text((8, 10), titulo, fill="black", font=F(26))
y = 50
for f in faixas:
    fim.paste(f, (0, y))
    y += f.height + 16
fim.save(saida)
print(saida, fim.size)
