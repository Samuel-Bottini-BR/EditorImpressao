"""Uma imagem por página do PDF editado: à esquerda a mesma página no original (a metade da folha do scan, com 22 mm a mais do
lado da lombada; o tracinho vermelho na faixa cinza do alto mostra onde o programa dividiu, para ver o que ficou junto do corte), à direita a página editada, na mesma escala. Só lê os PDFs.

Ligação (Filosofia e história da cultura III; tirada do projeto guardado e conferida em cada imagem pelo número impresso): a p. 1 é a metade
direita da folha 1; depois cada folha dá duas páginas, par = esquerda, ímpar = direita, pulando as folhas repetidas 22, 25 e 38. O número
impresso é N + 4 no livro todo.
Uso: python lado_a_lado.py <pasta com o.pdf e e.pdf> <pasta-saida> [dpi=85] [de] [ate]
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont

MAIS = 0.08   # parte da largura da folha mostrada além da linha da divisão (22 mm)
LINHA = (0.4931, 0.4884, 0.4907, 0.5013, 0.4956, 0.4968, 0.4999, 0.5015, 0.494, 0.494, 0.502, 0.4998, 0.4998, 0.4895, 0.4937, 0.4843, 0.5001, 0.4917, 0.485, 0.4942,
         0.4891, 0.4945, 0.4947, 0.4872, 0.4582, 0.4735, 0.4889, 0.4956, 0.4979, 0.5013, 0.5025, 0.5006, 0.4974, 0.5042, 0.4974, 0.5006, 0.5004, 0.4976, 0.5008, 0.4938,
         0.4917, 0.4957, 0.5019, 0.5041, 0.4996, 0.4987, 0.4914, 0.4942, 0.4985, 0.4943, 0.5025, 0.4959, 0.4888, 0.4963, 0.4989, 0.4955, 0.4993, 0.4956, 0.4951, 0.498,
         0.4888, 0.5002, 0.5, 0.5, 0.4929, 0.4927, 0.4963, 0.5025, 0.5041, 0.4957, 0.4917, 0.4974, 0.5015, 0.4967, 0.5025, 0.5049, 0.4991, 0.4792, 0.4933, 0.4903,
         0.4698, 0.485, 0.49, 0.473, 0.4662, 0.4757, 0.4648, 0.4668, 0.4779, 0.4902, 0.4639, 0.4628, 0.4956, 0.4803, 0.504, 0.4747, 0.4696, 0.4786, 0.5054, 0.5064,
         0.4772, 0.5)   # onde o programa dividiu cada folha (do projeto guardado)
TIRADAS = (22, 25, 38)   # folhas repetidas (iguais a 23, 26 e 39) que quem editou tirou inteiras
FOLHAS = [f for f in range(1, 103) if f not in TIRADAS]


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
