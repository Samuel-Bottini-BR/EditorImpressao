"""Folha de contato das páginas de um PDF editado (pequenas, com o número), para ver a estrutura. Só lê o PDF.
Uso: python contato_do_editado.py <editado.pdf> <saida.png> <de> <ate>
"""
import sys
import fitz
from PIL import Image, ImageDraw, ImageFont

def main(pdf, saida, de, ate):
    d = fitz.open(pdf); de, ate = int(de), min(int(ate), d.page_count)
    f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 20)
    W, H, C = 230, 350, 10
    n = ate - de + 1; lin = (n + C - 1) // C
    tela = Image.new("RGB", (C * W, lin * H), (70, 70, 70))
    for k, i in enumerate(range(de - 1, ate)):
        p = d[i]; z = (H - 30) / 792 * 0.95 * 792 / max(p.rect.height, 1)
        z = min((W - 8) / p.rect.width, (H - 30) / p.rect.height)
        pix = p.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        x, y = (k % C) * W, (k // C) * H
        tela.paste(im, (x + 4, y + 26))
        ImageDraw.Draw(tela).text((x + 4, y + 1), f"p. {i+1}", fill=(255, 255, 120), font=f)
    tela.save(saida)

if __name__ == "__main__":
    main(*sys.argv[1:5])
