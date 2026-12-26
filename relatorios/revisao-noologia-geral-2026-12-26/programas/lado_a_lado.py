"""Uma imagem por página do PDF editado: à esquerda a mesma página no original (a metade da folha do scan, com 5% a mais do
lado da lombada, para ver o que ficou junto do corte), à direita a página editada, na mesma escala. Só lê os PDFs.

Ligação (vista na folha de contato e conferida em cada imagem pelo número impresso): só a primeira metade do scan, em
branco, saiu; então a página N do PDF é a metade N+1: folha (N+2)//2, esquerda quando N é par. Número impresso: ver livro().
Uso: python lado_a_lado.py <pasta com o.pdf e e.pdf> <pasta-saida> [dpi=85] [de] [ate]
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont

MAIS = 0.05   # parte da largura da folha mostrada além do meio


def metade(p, lado):
    """Retângulo (pontos) da metade 'esq' ou 'dir' da folha, com a sobra do lado da lombada."""
    r = p.rect
    if lado == "esq":
        return fitz.Rect(r.x0, r.y0, r.x0 + r.width * (.5 + MAIS), r.y1)
    return fitz.Rect(r.x0 + r.width * (.5 - MAIS), r.y0, r.x1, r.y1)


def livro(n):
    """Número impresso no livro da página n do PDF."""
    return n + (4 if n == 1 else 6 if n <= 83 else 8)      # faltam no scan a 6 e a 7 (depois da p. 1) e a 90 e a 91 (depois da p. 83)


def onde(n):
    """(folha, lado) do original de onde saiu a página n do PDF."""
    return (n + 2) // 2, "esq" if n % 2 == 0 else "dir"


def desenho(p, dpi, clip=None):
    x = p.get_pixmap(dpi=dpi, alpha=False, clip=clip)
    return Image.frombytes("RGB", (x.width, x.height), x.samples)


def main(pasta, saida, dpi=85, de=1, ate=9999):
    os.makedirs(saida, exist_ok=True)
    o, e = fitz.open(os.path.join(pasta, "o.pdf")), fitz.open(os.path.join(pasta, "e.pdf"))
    f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 17)
    for n in range(int(de), min(int(ate), e.page_count) + 1):
        folha, lado = onde(n)
        a = desenho(o[folha - 1], int(dpi), metade(o[folha - 1], lado))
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
