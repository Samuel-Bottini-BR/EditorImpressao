"""Uma imagem por página do PDF editado: à esquerda a mesma página no original (a metade da folha do scan, com 22 mm a mais do
lado da lombada; o tracinho vermelho na faixa cinza do alto mostra onde o programa dividiu, para ver o que ficou junto do corte), à direita a página editada, na mesma escala. Só lê os PDFs.

Ligação (Filosofia e história da cultura II; tirada do projeto guardado e conferida em cada imagem pelo número impresso): a p. 1 é a metade
direita da folha 1; depois cada folha dá duas páginas, par = esquerda, ímpar = direita, pulando a folha repetida 86; as folhas 94 e 95 são a
mesma, e a p. 184 vem da esquerda da 95 e a p. 185 da direita da 94. O número impresso é N + 4 no livro todo.
Uso: python lado_a_lado.py <pasta com o.pdf e e.pdf> <pasta-saida> [dpi=85] [de] [ate]
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont

MAIS = 0.08   # parte da largura da folha mostrada além da linha da divisão (22 mm)
LINHA = (0.4874, 0.4899, 0.4913, 0.4962, 0.5016, 0.5005, 0.5044, 0.5096, 0.5007, 0.5025, 0.4987, 0.4991, 0.497, 0.5041, 0.4957, 0.493, 0.5041, 0.4885, 0.4855, 0.4989,
         0.4928, 0.4924, 0.4889, 0.4939, 0.49, 0.4747, 0.4856, 0.4877, 0.4887, 0.49, 0.4752, 0.4843, 0.4815, 0.486, 0.4855, 0.4832, 0.4865, 0.4774, 0.4821, 0.4866,
         0.4893, 0.491, 0.4793, 0.4915, 0.4842, 0.4911, 0.4853, 0.4968, 0.4843, 0.4934, 0.4942, 0.4927, 0.4937, 0.4939, 0.4922, 0.4959, 0.4967, 0.4921, 0.4987, 0.5022,
         0.4991, 0.502, 0.4991, 0.5009, 0.5018, 0.5037, 0.5008, 0.5008, 0.5025, 0.4894, 0.5008, 0.4979, 0.4991, 0.4912, 0.4934, 0.4963, 0.4946, 0.4963, 0.4781, 0.4784,
         0.4724, 0.4826, 0.4812, 0.4781, 0.4707, 0.482, 0.4794, 0.4679, 0.4696, 0.4912, 0.4725, 0.4661, 0.4734, 0.4718, 0.4702, 0.4741, 0.4717, 0.4724, 0.4822, 0.4858,
         0.5233, 0.4784, 0.4468)   # onde o programa dividiu cada folha (do projeto guardado)
TIRADAS = (86,)   # folha repetida (e igual a 87) que quem editou tirou inteira
FOLHAS = [f for f in range(1, 104) if f not in (86, 95)]   # as folhas 94 e 95 sao a mesma e dao um par so: a p. 184 e a esquerda da 95, a 185 e a direita da 94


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
    if n == 184: return 95, "esq"
    if n == 185: return 94, "dir"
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
