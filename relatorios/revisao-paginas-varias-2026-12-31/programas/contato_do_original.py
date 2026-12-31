"""Folhas de contato do original (todas as folhas, pequenas, com o número), para ver de uma vez a estrutura do scan:
capa, páginas em branco, a passagem do volume I para o II, folhas fotografadas duas vezes. Só lê o PDF.
Uso: python contato_do_original.py <original.pdf> <pasta-saida> [por_imagem=30]
"""
import sys, os
import fitz
from PIL import Image, ImageDraw, ImageFont

def main(pdf, saida, n=30):
    os.makedirs(saida, exist_ok=True)
    d = fitz.open(pdf)
    f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 22)
    W, H, C = 420, 300, 5
    for ini in range(0, d.page_count, n):
        nums = range(ini, min(ini + n, d.page_count))
        lin = (len(nums) + C - 1) // C
        tela = Image.new("RGB", (C * W, lin * H), (70, 70, 70))
        for k, i in enumerate(nums):
            p = d[i]
            z = min((W - 10) / p.rect.width, (H - 34) / p.rect.height)
            pix = p.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False)
            im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            x, y = (k % C) * W, (k // C) * H
            tela.paste(im, (x + 5, y + 30))
            ImageDraw.Draw(tela).text((x + 6, y + 2), f"folha {i+1}", fill=(255, 255, 120), font=f)
        tela.save(os.path.join(saida, f"contato_{ini+1:03d}.png"))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], *(int(a) for a in sys.argv[3:]))
