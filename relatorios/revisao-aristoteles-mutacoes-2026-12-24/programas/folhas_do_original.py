"""Desenha algumas folhas do original (inteiras, pequenas) numa imagem só, para achar a regra "página do PDF -> metade
do scan" e ver as metades que ficaram de fora. Só lê o PDF.
Uso: python folhas_do_original.py <original.pdf> <saida.png> <folhas separadas por vírgula> [dpi]
"""
import sys
import fitz
from PIL import Image, ImageDraw, ImageFont


def main(pdf, saida, folhas, dpi=40):
    d = fitz.open(pdf)
    ims = []
    for f in folhas:
        p = d[f - 1].get_pixmap(dpi=dpi, alpha=False)
        ims.append((f, Image.frombytes("RGB", (p.width, p.height), p.samples)))
    w = max(i.width for _, i in ims)
    h = sum(i.height + 24 for _, i in ims)
    tela = Image.new("RGB", (w, h), (90, 90, 90))
    dr = ImageDraw.Draw(tela)
    try:
        fo = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 16)
    except OSError:
        fo = ImageFont.load_default()
    y = 0
    for f, i in ims:
        dr.text((4, y + 2), f"folha {f}", fill=(255, 255, 160), font=fo)
        tela.paste(i, (0, y + 24))
        y += i.height + 24
    tela.save(saida)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")],
         int(sys.argv[4]) if len(sys.argv) > 4 else 40)
