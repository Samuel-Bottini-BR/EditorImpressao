"""Mostra pares de folhas do livro ORIGINAL lado a lado (as que `folhas_repetidas.py` apontou), uma linha por par, com
um pedaço de perto do meio de cada folha, para dizer de olho se é mesmo a mesma folha fotografada duas vezes.

Uso: python ver_folhas.py <original.pdf> <saida.png> <a-b,c-d,...> [largura=520]
Cada linha: folha a inteira | folha b inteira | o pedaço de perto (alto da página da direita) de a | o mesmo de b.
Só lê o PDF. Continuação 2 (24/12).
"""
import sys

import fitz
from PIL import Image, ImageDraw, ImageFont


def folha(doc, n, largura):
    pix = doc[n - 1].get_pixmap(dpi=110, colorspace=fitz.csGRAY, alpha=False)
    im = Image.frombytes("L", (pix.width, pix.height), pix.samples)
    perto = im.crop((int(im.width * 0.55), int(im.height * 0.08), int(im.width * 0.95), int(im.height * 0.30)))
    inteira = im.resize((largura, round(im.height * largura / im.width)))
    perto = perto.resize((largura, round(perto.height * largura / perto.width)))
    return inteira, perto


def main():
    pdf, saida, pares = sys.argv[1], sys.argv[2], sys.argv[3]
    largura = int(sys.argv[4]) if len(sys.argv) > 4 else 520
    doc = fitz.open(pdf)
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 22)
    linhas = []
    for par in pares.split(","):
        a, b = (int(x) for x in par.split("-"))
        (ia, pa), (ib, pb) = folha(doc, a, largura), folha(doc, b, largura)
        h = max(ia.height, ib.height, pa.height + 30) + 34
        cel = Image.new("L", (largura * 4 + 30, h), 140)
        d = ImageDraw.Draw(cel)
        for k, (im, rot) in enumerate(((ia, f"folha {a}"), (ib, f"folha {b}"), (pa, f"folha {a}, de perto"),
                                       (pb, f"folha {b}, de perto"))):
            cel.paste(im, (k * (largura + 10), 32))
            d.text((k * (largura + 10) + 4, 4), rot, fill=0, font=fonte)
        linhas.append(cel)
    total = Image.new("L", (linhas[0].width, sum(l.height + 8 for l in linhas)), 255)
    y = 0
    for l in linhas:
        total.paste(l, (0, y)); y += l.height + 8
    total.save(saida)
    print(saida)


if __name__ == "__main__":
    main()
