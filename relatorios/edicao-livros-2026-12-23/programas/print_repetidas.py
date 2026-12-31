"""O print das folhas fotografadas duas vezes, no modelo do girar: uma faixa por par, à esquerda a folha que FICA (verde) e à
direita a que SAI (laranja), com o alto das duas de perto para se ler que é o mesmo texto (D-1130: "conferir essas folhas
reptidas se realmente são reptidas e excluir se forem").

Uso: python print_repetidas.py <livro.pdf> <saida.png> "<título>" <fica>-<sai>[:frase] [...]
Ex.: python print_repetidas.py convite.pdf ../prints/convite-repetidas.png "Convite à filosofia" 57-58 "84-83:a folha dobrou"
Só lê o PDF. Seguro mudar: tamanhos e cores.
"""
import sys

import fitz
from PIL import Image, ImageDraw, ImageFont

from lugares import LIVROS

F = lambda t: ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", t)
W = 900


def folha(doc, n):
    p = doc[n - 1]
    z = W / p.rect.width
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def main():
    doc = fitz.open(LIVROS / sys.argv[1])
    linhas = []
    for par in sys.argv[4:]:
        nums, _, frase = par.partition(":")
        fica, sai = (int(x) for x in nums.split("-"))
        a, b = folha(doc, fica), folha(doc, sai)
        h = max(a.height, b.height) + 46
        cel = Image.new("RGB", (2 * W + 20, h + 10), "white")
        d = ImageDraw.Draw(cel)
        for k, (im, cor, txt) in enumerate(((a, "#2e7d32", f"FICA: folha {fica} do scan"),
                                            (b, "#d9730d", f"SAI: folha {sai} do scan" + (f" ({frase})" if frase else "")))):
            x = k * (W + 20)
            d.rectangle([x, 0, x + W, 42], fill=cor)
            d.text((x + 10, 7), txt, fill="white", font=F(24))
            cel.paste(im, (x, 44))
            d.rectangle([x, 44, x + im.width - 1, 44 + im.height - 1], outline=cor, width=4)
        linhas.append(cel)
    t = Image.new("RGB", (2 * W + 20, 54 + sum(l.height + 6 for l in linhas)), "white")
    ImageDraw.Draw(t).text((8, 10), sys.argv[3], fill="black", font=F(28))
    y = 54
    for l in linhas:
        t.paste(l, (0, y))
        y += l.height + 6
    t.save(sys.argv[2])
    print(sys.argv[2], t.size)


if __name__ == "__main__":
    main()
