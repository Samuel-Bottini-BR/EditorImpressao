"""Uma imagem por página do PDF editado: à esquerda a mesma página no original (a metade da folha do scan, com 22 mm a mais do
lado da lombada; o tracinho vermelho na faixa cinza do alto mostra onde o programa dividiu, para ver o que ficou junto do corte), à direita a página editada, na mesma escala. Só lê os PDFs.

Ligação (Filosofia e cosmovisão; conferida em cada imagem pelo número impresso): a p. 1 é a folha 2 inteira (folha de rosto), posta por quem
editou na frente da folha 1; as p. 2 e 3 são a folha 1; da p. 4 em diante, folha N//2 + 1. Par = metade esquerda, ímpar = direita. A metade direita
da folha 133 saiu. O número impresso é N + 4 no livro todo.
Uso: python lado_a_lado.py <pasta com o.pdf e e.pdf> <pasta-saida> [dpi=85] [de] [ate]
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont

MAIS = 0.08   # parte da largura da folha mostrada além da linha da divisão (22 mm)
LINHA = (0.453, 0.633, 0.451, 0.5, 0.47, 0.369, 0.5, 0.573, 0.465, 0.487, 0.466, 0.575, 0.458, 0.525, 0.466, 0.533, 0.422, 0.583, 0.414, 0.575,
         0.424, 0.478, 0.435, 0.486, 0.506, 0.533, 0.515, 0.576, 0.422, 0.571, 0.464, 0.531, 0.432, 0.537, 0.42, 0.538, 0.47, 0.554, 0.463, 0.533,
         0.467, 0.541, 0.464, 0.573, 0.46, 0.501, 0.463, 0.573, 0.447, 0.581, 0.422, 0.584, 0.418, 0.499, 0.453, 0.497, 0.504, 0.581, 0.299, 0.5,
         0.417, 0.568, 0.485, 0.493, 0.42, 0.584, 0.426, 0.495, 0.425, 0.506, 0.425, 0.592, 0.464, 0.586, 0.457, 0.556, 0.454, 0.554, 0.461, 0.554,
         0.466, 0.554, 0.454, 0.549, 0.455, 0.547, 0.464, 0.552, 0.496, 0.584, 0.455, 0.509, 0.415, 0.512, 0.418, 0.514, 0.411, 0.498, 0.413, 0.592,
         0.419, 0.506, 0.479, 0.583, 0.422, 0.583, 0.488, 0.509, 0.418, 0.525, 0.443, 0.554, 0.415, 0.547, 0.45, 0.551, 0.441, 0.549, 0.446, 0.543,
         0.482, 0.547, 0.441, 0.536, 0.443, 0.542, 0.444, 0.546, 0.445, 0.56, 0.44, 0.59, 0.5,)   # onde o programa dividiu cada folha (do projeto guardado); a dobra vai de um lado para o outro, de 41% a 59%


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
    if n == 1: return 2, "toda"
    if n in (2, 3): return 1, "esq" if n == 2 else "dir"
    return n // 2 + 1, "esq" if n % 2 == 0 else "dir"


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
