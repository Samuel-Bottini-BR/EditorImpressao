"""Mosaico de algumas páginas de um PDF (as que eu peço), com o número de cada uma, para abrir de uma vez.

Uso: python paginas_do_pdf.py <pdf> <saida.png> <páginas: 1,5,9-12> [largura de cada uma, de fábrica 300]
Só lê o PDF. Continuação de 24/12 (para olhar as páginas que riscas.py ou o "Para revisar" apontam).
"""
import sys
import fitz
from PIL import Image, ImageDraw, ImageFont


def nums(t):
    out = []
    for p in t.split(","):
        if "-" in p:
            a, b = p.split("-"); out += range(int(a), int(b) + 1)
        elif p:
            out.append(int(p))
    return out


def main():
    pdf, saida, pags = sys.argv[1], sys.argv[2], nums(sys.argv[3])
    larg = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    doc = fitz.open(pdf)
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 18)
    cels = []
    for n in pags:
        pg = doc[n - 1]
        z = larg / pg.rect.width
        pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        cel = Image.new("RGB", (larg + 10, im.height + 30), "#888")
        cel.paste(im, (5, 28))
        ImageDraw.Draw(cel).text((5, 4), f"p. {n}", fill="red", font=fonte)
        cels.append(cel)
    col = 6
    h = max(c.height for c in cels)
    w = larg + 10
    mos = Image.new("RGB", (col * w, ((len(cels) + col - 1) // col) * h), "white")
    for i, c in enumerate(cels):
        mos.paste(c, ((i % col) * w, (i // col) * h))
    mos.save(saida)
    print(saida, mos.size)


if __name__ == "__main__":
    main()
