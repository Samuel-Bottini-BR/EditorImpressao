"""Monta os prints dos erros achados na revisão do "Filosofia Concreta, tomo 1", no modelo do girar: uma imagem com
título e uma linha dizendo o livro e as páginas; uma faixa azul com o ORIGINAL (o scan) e uma faixa laranja com o
EDITADO (o PDF que vai imprimir), as mesmas páginas na mesma ordem, com o número de cada uma em cima; o que olhar
circulado em vermelho, sem cobrir o conteúdo.

Uso (da pasta da cópia de trabalho):
    python relatorios/revisao-filosofia-concreta-1-2026-12-24/programas/prints_dos_erros.py <original.pdf> <editado.pdf>

Grava em relatorios/revisao-filosofia-concreta-1-2026-12-24/prints/. Só lê os PDFs.

A página editada N sai da metade N+1 do original (folha (N+2)//2; esquerda se N+1 é ímpar), porque a metade em branco
da folha 1 foi tirada (conferido página por página na revisão).
"""

from __future__ import annotations

import sys
from pathlib import Path

import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PASTA = Path("relatorios/revisao-filosofia-concreta-1-2026-12-24/prints")
DPI = 100
ALT = 760          # altura de cada página na faixa, em pontos da imagem
AZUL, LARANJA, VERDE, VERMELHO = (40, 90, 170), (215, 120, 20), (40, 140, 60), (220, 0, 0)


def fonte(tam):
    for nome in (r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\segoeui.ttf"):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            pass
    return ImageFont.load_default()


def render(doc, n):
    pix = doc[n - 1].get_pixmap(dpi=DPI, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def metade_original(od, n_editado):
    h = n_editado + 1
    folha = (h + 1) // 2
    im = render(od, folha)
    w, a = im.size
    return im.crop((0, 0, w // 2, a)) if h % 2 == 1 else im.crop((w // 2, 0, w, a))


def topo_da_tinta(im):
    """A primeira linha (de cima) com tinta, e a coluna do meio dela: para circular o cabeçalho."""
    g = np.asarray(im.convert("L"))
    linhas = np.nonzero((g < 128).sum(axis=1) > 3)[0]
    return int(linhas[0]) if len(linhas) else 0


def com_borda(im):
    b = Image.new("RGB", (im.width + 4, im.height + 4), (120, 120, 120))
    b.paste(im, (2, 2))
    return b


def escala(im, alt):
    return im.resize((max(1, round(im.width * alt / im.height)), alt), Image.LANCZOS), alt / im.height


def faixa(paginas, titulo, frase, cor, circular_topo=False, larg_total=None):
    """Uma faixa: título grande na cor, a frase, e as páginas lado a lado com o nome em cima."""
    f_tit, f_fr, f_nome = fonte(40), fonte(26), fonte(28)
    blocos = []
    for nome, im, circ in paginas:
        im2, k = escala(im, ALT)
        im2 = com_borda(im2)
        d = ImageDraw.Draw(im2)
        if circular_topo and circ:
            y = topo_da_tinta(im) * k
            d.rounded_rectangle([6, y - 16, im2.width - 6, y + 22], radius=18, outline=VERMELHO, width=4)
        blocos.append((nome, im2, circ))
    largura = sum(b[1].width for b in blocos) + 40 * (len(blocos) + 1)
    largura = max(largura, larg_total or 0)
    tela = Image.new("RGB", (largura, 150 + 50 + ALT + 30), (255, 255, 255))
    d = ImageDraw.Draw(tela)
    d.rectangle([0, 0, largura, 140], fill=cor)
    d.text((30, 18), titulo, fill=(255, 255, 255), font=f_tit)
    d.text((30, 85), frase, fill=(255, 255, 255), font=f_fr)
    x = 40
    for nome, im2, circ in blocos:
        d.text((x, 152), nome, fill=VERMELHO if circ else (0, 0, 0), font=f_nome)
        tela.paste(im2, (x, 200))
        x += im2.width + 40
    return tela


def juntar(titulo, linha, faixas, destino):
    """titulo: uma linha; linha: o livro, as páginas e o caminho, em até 3 linhas separadas por '\n'."""
    f_t, f_l = fonte(40), fonte(26)
    linhas = linha.split("\n")
    medir = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    larg = max([f.width for f in faixas] + [int(medir.textlength(titulo, font=f_t)) + 60] +
               [int(medir.textlength(t, font=f_l)) + 60 for t in linhas])
    topo = 90 + 38 * len(linhas) + 20
    alt = topo + sum(f.height + 20 for f in faixas)
    tela = Image.new("RGB", (larg, alt), (245, 245, 245))
    d = ImageDraw.Draw(tela)
    d.text((30, 20), titulo, fill=(0, 0, 0), font=f_t)
    for i, t in enumerate(linhas):
        d.text((30, 85 + 38 * i), t, fill=(60, 60, 60), font=f_l)
    y = topo
    for f in faixas:
        tela.paste(f, (0, y))
        y += f.height + 20
    tela.save(destino)
    print("gravado", destino)


def erro_1_cabecalho(od, ed):
    """As páginas curtas de fim de capítulo: o cabeçalho e o número saem mais baixos que na página ao lado."""
    for par, nome in (((22, 23), "erro-1-cabecalho-mais-baixo-p26-27.png"),
                      ((124, 125), "erro-1-cabecalho-mais-baixo-p128-129.png")):
        a, b = par
        pa, pb = a + 4, b + 4   # número impresso no livro
        orig = [(f"página {pa} do livro", metade_original(od, a), False),
                (f"página {pb} do livro", metade_original(od, b), True)]
        edit = [(f"página {pa} do livro (p. {a} do PDF)", render(ed, a), False),
                (f"página {pb} do livro (p. {b} do PDF)", render(ed, b), True)]
        f1 = faixa(orig, "ORIGINAL (o scan)",
                   f"o cabeçalho e o número das páginas {pa} e {pb} ficam na mesma altura", AZUL, True)
        f2 = faixa(edit, "EDITADO (o PDF que vai imprimir)",
                   f"na página {pb}, que é curta, o cabeçalho e o número descem uns 3 cm", LARANJA, True,
                   larg_total=f1.width)
        juntar(f"Erro 1 — cabeçalho mais baixo na página curta",
               f"Filosofia Concreta, tomo 1 · páginas {pa} e {pb} do livro, uma de frente para a outra\n"
               "caminho: dividido, endireitado, cortado seguindo o conteúdo,\n"
               "Preto e branco, Margens iguais (como saiu no PDF gravado)",
               [f1, f2], PASTA / nome)


def erro_2_brancas(od, ed):
    """As páginas deixadas em branco saem 3,4 mm mais estreitas (8 de 10)."""
    pags = [(5, False), (6, True), (7, False)]
    def com_largura(im, doc, n):
        w = doc[n - 1].rect.width / 72 * 25.4
        return f"p. {n} do PDF · {w:.1f} mm de largura"
    edit = [(com_largura(None, ed, n), render(ed, n), c) for n, c in pags]
    f_tit = fonte(26)
    # desenha a página editada de verdade (com o tamanho dela), na mesma escala: a branca fica mais estreita
    blocos = []
    for nome, im, c in edit:
        blocos.append((nome, im, c))
    altura = max(im.height for _, im, _ in blocos)
    k = ALT / altura
    largura = sum(round(im.width * k) + 4 for _, im, _ in blocos) + 60 * (len(blocos) + 1)
    tela = Image.new("RGB", (max(largura, 1500), 150 + 60 + ALT + 40), (255, 255, 255))
    d = ImageDraw.Draw(tela)
    d.rectangle([0, 0, tela.width, 140], fill=LARANJA)
    d.text((30, 18), "EDITADO (o PDF que vai imprimir)", fill=(255, 255, 255), font=fonte(40))
    d.text((30, 85), "a página 6, deixada em branco, é mais estreita que as vizinhas", fill=(255, 255, 255), font=f_tit)
    x = 60
    for nome, im, c in blocos:
        im2 = com_borda(im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS))
        d.text((x, 155), nome, fill=VERMELHO if c else (0, 0, 0), font=fonte(24))
        tela.paste(im2, (x, 200))
        if c:
            d.rectangle([x - 8, 192, x + im2.width + 8, 200 + im2.height + 8], outline=VERMELHO, width=5)
        x += im2.width + 60
    juntar("Erro 2 — página deixada em branco mais estreita",
           "Filosofia Concreta, tomo 1 · páginas 5, 6 e 7 do PDF (a 6 é o verso em branco do índice)\n"
           "mesma escala nas três; o contorno cinza é a beirada da página",
           [tela], PASTA / "erro-2-pagina-branca-mais-estreita.png")


def main(argv):
    od, ed = fitz.open(argv[0]), fitz.open(argv[1])
    PASTA.mkdir(parents=True, exist_ok=True)
    erro_1_cabecalho(od, ed)
    erro_2_brancas(od, ed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
