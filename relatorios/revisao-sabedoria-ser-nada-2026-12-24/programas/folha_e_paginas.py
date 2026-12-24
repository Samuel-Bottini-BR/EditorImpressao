"""Uma imagem por folha do original: a folha inteira à esquerda (como foi fotografada, o livro aberto) e, à direita, as
duas páginas editadas que saíram dela, na mesma escala, a par à esquerda e a ímpar à direita, como o livro aberto fica.
Assim cada imagem mostra ao mesmo tempo a ligação com o original e o par de páginas de frente (cabeçalho e pé
alinhados?). Só lê os PDFs.

Ligação (vista nas folhas de contato e conferida em cada imagem): metades do scan em ordem (folha f esquerda = metade
2f-1, direita = 2f); volume I p. N = metade N + 3; volume II p. N = metade N + 233. A folha 117 dá a última página do
volume I (esquerda) e a primeira do volume II (direita).
Uso: python folha_e_paginas.py <pasta com orig.pdf, v1.pdf, v2.pdf> <pasta-saida> [dpi=85] [folha_de] [folha_ate]
"""
import sys, os
import fitz
from PIL import Image, ImageDraw, ImageFont

def render(p, dpi):
    pix = p.get_pixmap(dpi=dpi, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)

def paginas_da_folha(folha, n1, n2):
    """[(volume, página, lado)] das páginas editadas que saíram da folha."""
    r = []
    for h, lado in ((2 * folha - 1, "esq"), (2 * folha, "dir")):
        if 1 <= h - 3 <= n1:
            r.append(("I", h - 3, lado))
        elif 1 <= h - 233 <= n2:
            r.append(("II", h - 233, lado))
    return r

def main(pasta, saida, dpi=85, de=2, ate=205):
    dpi, de, ate = int(dpi), int(de), int(ate)
    os.makedirs(saida, exist_ok=True)
    o = fitz.open(os.path.join(pasta, "orig.pdf"))
    v = {"I": fitz.open(os.path.join(pasta, "v1.pdf")), "II": fitz.open(os.path.join(pasta, "v2.pdf"))}
    f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 18)
    for folha in range(de, ate + 1):
        im = render(o[folha - 1], dpi)
        pags = paginas_da_folha(folha, v["I"].page_count, v["II"].page_count)
        pw = int(138.7 / 25.4 * dpi) + 4
        ph = int(198.3 / 25.4 * dpi) + 4
        W = im.width + 30 + 2 * pw + 10
        H = max(im.height, ph) + 30
        tela = Image.new("RGB", (W, H), (90, 90, 90))
        tela.paste(im, (0, 30))
        dr = ImageDraw.Draw(tela)
        dr.text((6, 4), f"ORIGINAL folha {folha}", fill=(255, 255, 160), font=f)
        for vol, n, lado in pags:
            e = render(v[vol][n - 1], dpi)
            e2 = Image.new("RGB", (e.width + 4, e.height + 4), (150, 150, 150)); e2.paste(e, (2, 2))
            x = im.width + 30 + (0 if lado == "esq" else pw + 10)
            tela.paste(e2, (x, 30))
            dr.text((x + 4, 4), f"VOL {vol} p.{n}", fill=(160, 255, 160), font=f)
        tela.save(os.path.join(saida, f"folha{folha:03d}.png"))

if __name__ == "__main__":
    main(*sys.argv[1:])
