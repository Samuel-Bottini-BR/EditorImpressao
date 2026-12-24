"""Olhar o livro antes de editar, gastando pouco: as primeiras e as últimas folhas grandes (capa, guardas, folha de rosto,
colofão) e o meio pequeno, numa imagem só; e o tamanho declarado e os pontos da imagem (a lição dos LuraDocument).

Uso: python olhar_livro.py <pdf> <saida.png> [quantas do começo, de fábrica 8] [quantas do fim, de fábrica 4]
Só lê o PDF. Continuação de 24/12.
"""
import sys
import fitz
from PIL import Image, ImageDraw, ImageFont


def main():
    pdf, saida = sys.argv[1], sys.argv[2]
    ini = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    fim = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    d = fitz.open(pdf)
    n = d.page_count
    p0 = d[0]
    ims = d.get_page_images(0)
    print(f"{n} folhas; tamanho declarado {p0.rect.width / 72 * 2.54:.1f} x {p0.rect.height / 72 * 2.54:.1f} cm;",
          f"imagem {ims[0][2]} x {ims[0][3]} pontos = {ims[0][2] / (p0.rect.width / 72):.0f} por polegada" if ims else "sem imagem")
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 16)
    grandes = list(range(min(ini, n))) + list(range(max(ini, n - fim), n))
    cels = []
    for i in grandes:
        pg = d[i]
        z = 330 / pg.rect.width
        pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        c = Image.new("RGB", (340, im.height + 24), "#777")
        c.paste(im, (5, 22))
        ImageDraw.Draw(c).text((5, 2), f"folha {i + 1}", fill="yellow", font=fonte)
        cels.append(c)
    col = 6
    h = max(c.height for c in cels)
    mos = Image.new("RGB", (col * 340, ((len(cels) + col - 1) // col) * h), "white")
    for k, c in enumerate(cels):
        mos.paste(c, ((k % col) * 340, (k // col) * h))
    mos.save(saida)
    print(saida)


if __name__ == "__main__":
    main()
