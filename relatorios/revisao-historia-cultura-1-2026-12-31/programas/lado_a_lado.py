"""Uma imagem por página do PDF editado: à esquerda a mesma página no original (a metade da folha do scan, com 22 mm a mais do
lado da lombada; o tracinho vermelho na faixa cinza do alto mostra onde o programa dividiu, para ver o que ficou junto do corte), à direita a página editada, na mesma escala. Só lê os PDFs.

Ligação (Filosofia e história da cultura I; tirada do projeto guardado e conferida em cada imagem pelo número impresso): a p. 1 é a metade
direita da folha 1; depois cada folha dá duas páginas, par = esquerda, ímpar = direita, pulando as folhas repetidas 7, 25 e 76; a p. 209 é a
metade direita da folha 108. O número impresso é N + 4 no livro todo.
Uso: python lado_a_lado.py <pasta com o.pdf e e.pdf> <pasta-saida> [dpi=85] [de] [ate]
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont

MAIS = 0.08   # parte da largura da folha mostrada além da linha da divisão (22 mm)
LINHA = (0.5204, 0.5242, 0.5262, 0.5269, 0.53, 0.5187, 0.5284, 0.5315, 0.5378, 0.539, 0.5277, 0.535, 0.5359, 0.5285, 0.532, 0.5283, 0.5336, 0.5226, 0.5304, 0.525,
         0.5232, 0.5304, 0.5374, 0.5293, 0.5261, 0.5321, 0.5296, 0.5276, 0.5055, 0.5093, 0.5066, 0.5055, 0.5094, 0.5055, 0.5178, 0.5094, 0.5082, 0.5117, 0.5085, 0.5062,
         0.5127, 0.5214, 0.5233, 0.5245, 0.5229, 0.5233, 0.521, 0.528, 0.5353, 0.5353, 0.5363, 0.5343, 0.539, 0.5406, 0.539, 0.5339, 0.5439, 0.539, 0.5261, 0.5374,
         0.5433, 0.5423, 0.546, 0.5421, 0.541, 0.5293, 0.5304, 0.5449, 0.5257, 0.5229, 0.5281, 0.529, 0.507, 0.5363, 0.5039, 0.5363, 0.5332, 0.5224, 0.523, 0.5298,
         0.5347, 0.5347, 0.5261, 0.5277, 0.5261, 0.5246, 0.516, 0.5304, 0.5246, 0.523, 0.5273, 0.5138, 0.5153, 0.5175, 0.5175, 0.5269, 0.525, 0.5273, 0.5312, 0.5133,
         0.5069, 0.5133, 0.5125, 0.5218, 0.5343, 0.5125, 0.5152, 0.5172)   # onde o programa dividiu cada folha (do projeto guardado)
TIRADAS = (7, 25, 76)   # folhas repetidas que quem editou tirou
FOLHAS = [f for f in range(1, 109) if f not in TIRADAS]


def metade(p, lado):
    """Retângulo (pontos) da metade 'esq' ou 'dir' da folha, com a sobra do lado da lombada, a partir da linha da divisão desta folha."""
    r = p.rect; x = r.x0 + r.width * LINHA[p.number]
    if lado == "toda": return r
    if lado == "esq": return fitz.Rect(r.x0, r.y0, x + r.width * MAIS, r.y1)
    return fitz.Rect(x - r.width * MAIS, r.y0, r.x1, r.y1)


def livro(n):
    """Número impresso no livro da página n do PDF."""
    return n + 4


def onde(n):
    """(folha, lado) do original de onde saiu a página n do PDF."""
    return FOLHAS[n // 2], "esq" if n % 2 == 0 else "dir"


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
        x = 3 + (a.width * LINHA[folha - 1] / (LINHA[folha - 1] + MAIS) if lado == "esq" else a.width * MAIS / (1 - LINHA[folha - 1] + MAIS))
        if lado != "toda": d.rectangle([x - 1, 20, x + 1, 27], fill=(255, 0, 0)); d.rectangle([x - 1, 27 + a.height, x + 1, 27 + a.height + 3], fill=(255, 0, 0))
        t.paste(a, (3, 27)); t.paste(b, (a.width + 20, 27))
        t.save(os.path.join(saida, f"p{n:03d}.png"))


if __name__ == "__main__":
    main(*sys.argv[1:])
