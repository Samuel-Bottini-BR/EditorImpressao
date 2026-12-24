"""Desenha, lado a lado, o alto (ou a página inteira) de várias páginas do PDF editado, com o número de cada uma em
cima, para comparar páginas repetidas e a numeração. Só lê o PDF; grava só a imagem pedida.

Uso: python topos_lado_a_lado.py <editado.pdf> <saida.png> <páginas separadas por vírgula> [fração_do_alto] [dpi]
"""
import sys

import fitz
from PIL import Image, ImageDraw, ImageFont


def main(pdf, saida, paginas, frac=0.45, dpi=70):
    d = fitz.open(pdf)
    try:
        fo = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 20)
    except OSError:
        fo = ImageFont.load_default()
    ims = []
    for n in paginas:
        p = d[n - 1].get_pixmap(dpi=dpi, alpha=False)
        im = Image.frombytes("RGB", (p.width, p.height), p.samples)
        ims.append((n, im.crop((0, 0, im.width, int(im.height * frac)))))
    gap = 16
    w = sum(i.width for _, i in ims) + gap * (len(ims) + 1)
    h = max(i.height for _, i in ims) + 40
    tela = Image.new("RGB", (w, h), (120, 120, 120))
    dr = ImageDraw.Draw(tela)
    x = gap
    for n, im in ims:
        dr.text((x, 6), f"PDF p. {n}", fill=(255, 255, 255), font=fo)
        tela.paste(im, (x, 34))
        x += im.width + gap
    tela.save(saida)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")],
         float(sys.argv[4]) if len(sys.argv) > 4 else 0.45, int(sys.argv[5]) if len(sys.argv) > 5 else 70)
