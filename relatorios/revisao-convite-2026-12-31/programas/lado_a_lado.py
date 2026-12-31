"""Uma imagem por página do PDF editado: à esquerda a mesma página no original (a metade da folha do scan, com 22 mm a mais do
lado da lombada; o tracinho vermelho na faixa cinza do alto mostra onde o programa dividiu, para ver o que ficou junto do corte), à direita a página editada, na mesma escala. Só lê os PDFs.

Ligação (Convite à filosofia; tirada do projeto guardado e conferida em cada imagem pelo número impresso): a p. 1 é a metade direita da folha 1;
depois cada folha dá duas páginas, par = esquerda, ímpar = direita, pulando as folhas repetidas 58, 83, 85 e 94; a p. 210 é a metade esquerda
da folha 110. O número impresso é N + 4 no livro todo.
Uso: python lado_a_lado.py <pasta com o.pdf e e.pdf> <pasta-saida> [dpi=85] [de] [ate]
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont

MAIS = 0.08   # parte da largura da folha mostrada além da linha da divisão (22 mm)
LINHA = (0.5121, 0.5202, 0.5214, 0.5441, 0.5562, 0.5573, 0.4767, 0.54, 0.5359, 0.5398, 0.5401, 0.512, 0.5122, 0.5111, 0.5108, 0.5162, 0.5424, 0.5469, 0.5149, 0.5185,
         0.5157, 0.5131, 0.5136, 0.5074, 0.5045, 0.5408, 0.5432, 0.5131, 0.5138, 0.5067, 0.5065, 0.5078, 0.5, 0.5253, 0.5363, 0.5097, 0.5089, 0.5074, 0.5079, 0.509,
         0.513, 0.5084, 0.5154, 0.5145, 0.5113, 0.5143, 0.5099, 0.5062, 0.5387, 0.5365, 0.5424, 0.5087, 0.5099, 0.5055, 0.5046, 0.5046, 0.5088, 0.5094, 0.5152, 0.4943,
         0.5136, 0.5111, 0.5097, 0.5042, 0.5067, 0.4755, 0.5127, 0.5113, 0.512, 0.5107, 0.5099, 0.515, 0.5113, 0.5009, 0.5107, 0.4617, 0.5127, 0.5122, 0.5122, 0.5068,
         0.5093, 0.5146, 0.7144, 0.5401, 0.5408, 0.5104, 0.5134, 0.4943, 0.5102, 0.4901, 0.4924, 0.4895, 0.485, 0.5033, 0.5454, 0.499, 0.5302, 0.4961, 0.4981, 0.5006,
         0.528, 0.5168, 0.4963, 0.4971, 0.4877, 0.5, 0.4852, 0.4992, 0.4985, 0.7475)   # onde o programa dividiu cada folha (do projeto guardado)
TIRADAS = (58, 83, 85, 94)   # folhas repetidas que quem editou tirou
FOLHAS = [f for f in range(1, 111) if f not in TIRADAS]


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
