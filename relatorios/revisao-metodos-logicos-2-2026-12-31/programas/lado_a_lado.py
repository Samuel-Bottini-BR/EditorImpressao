"""Uma imagem por página do PDF editado: à esquerda a mesma página no original (a metade da folha do scan, com 5% a mais do
lado da lombada, para ver o que ficou junto do corte), à direita a página editada, na mesma escala. Só lê os PDFs.

Ligação (Métodos lógicos e dialécticos, vol. II; conferida em cada imagem pelo número impresso): saíram a metade esquerda da folha 1 e as folhas
39 a 46, 61 e 80 inteiras (TIRADAS). Par = metade esquerda, ímpar = direita. O número impresso é N + 4 até a p. 76 e N + 20 da 77 em diante.
Uso: python lado_a_lado.py <pasta com o.pdf e e.pdf> <pasta-saida> [dpi=85] [de] [ate]
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont

TIRADAS = (39, 40, 41, 42, 43, 44, 45, 46, 61, 80)   # folhas do scan que quem editou tirou
MAIS = 0.05   # parte da largura da folha mostrada além do meio


def metade(p, lado):
    """Retângulo (pontos) da metade 'esq' ou 'dir' da folha, com a sobra do lado da lombada."""
    r = p.rect
    if lado == "esq":
        return fitz.Rect(r.x0, r.y0, r.x0 + r.width * (.5 + MAIS), r.y1)
    return fitz.Rect(r.x0 + r.width * (.5 - MAIS), r.y0, r.x1, r.y1)


def livro(n):
    """Número impresso no livro da página n do PDF."""
    return n + (4 if n <= 76 else 20)


def onde(n):
    """(folha, lado) do original de onde saiu a página n do PDF."""
    f = n // 2 + 1
    for t in TIRADAS:
        if f >= t: f += 1
    return f, "esq" if n % 2 == 0 else "dir"


def desenho(p, dpi, clip=None):
    x = p.get_pixmap(dpi=dpi, alpha=False, clip=clip)
    return Image.frombytes("RGB", (x.width, x.height), x.samples)


def main(pasta, saida, dpi=85, de=1, ate=9999):
    os.makedirs(saida, exist_ok=True)
    o, e = fitz.open(os.path.join(pasta, "o.pdf")), fitz.open(os.path.join(pasta, "e.pdf"))
    f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 17)
    for n in range(int(de), min(int(ate), e.page_count) + 1):
        folha, lado = onde(n)
        a = desenho(o[folha - 1], int(dpi), metade(o[folha - 1], lado)) if folha else Image.new("RGB", (400, 700), (200, 200, 200))
        b = desenho(e[n - 1], int(dpi))
        t = Image.new("RGB", (a.width + b.width + 26, max(a.height, b.height) + 30), (120, 120, 120))
        d = ImageDraw.Draw(t)
        d.text((6, 3), f"ORIGINAL folha {folha} {lado}", fill=(255, 255, 160), font=f)
        d.text((a.width + 22, 3), f"EDITADO p. {n} (livro {livro(n)})",
               fill=(160, 255, 160), font=f)
        t.paste(a, (3, 27)); t.paste(b, (a.width + 20, 27))
        t.save(os.path.join(saida, f"p{n:03d}.png"))


if __name__ == "__main__":
    main(*sys.argv[1:])
