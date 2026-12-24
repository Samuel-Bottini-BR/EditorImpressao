"""Monta os prints dos erros do Obres vol. 3 no modelo do girar (skill perguntar-ao-samuel): um título com o livro e a
página; uma faixa azul "ORIGINAL (o scan)" e uma faixa laranja "EDITADO (o PDF gravado)", cada uma com uma frase do
que se vê; as mesmas páginas, no mesmo enquadramento, em cima a página inteira e ao lado o pedaço de perto; o que
olhar circulado em vermelho no editado, sem cobrir o conteúdo.

Cada erro se descreve em ERROS (abaixo): as páginas do editado, o pedaço de perto (frações da página, separadas para o
original e o editado, porque o editado tem a margem branca em volta) e onde circular. Só lê os PDFs; grava os PNG na
pasta de saída.

Uso: python montar_prints.py <original.pdf> <editado.pdf> <ligacao.csv> <pasta-saida>
"""
import csv
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont

AZUL = (40, 90, 200)
LARANJA = (230, 120, 20)
VERMELHO = (220, 0, 0)

ERROS = [
    {
        "arquivo": "erro-1-marcas-da-biblioteca-p4.png",
        "titulo": "Erro 1 (pequeno) — o carimbo da biblioteca saiu pela metade",
        "linha": "Obres de Ramon Lull, vol. 3 — página 4 do PDF (verso da folha de rosto); sem corte, Tirar o fundo, Margens iguais",
        "azul": "No scan: o carimbo roxo da biblioteca e o número a lápis 17703, inteiros",
        "laranja": "No PDF: do carimbo sobram só pedaços soltos ('MAY', '953') que parecem sujeira; o número ficou",
        "pagina": 4,
        "perto_orig": (0.30, 0.15, 0.75, 0.38),
        "perto_edit": (0.35, 0.18, 0.75, 0.38),
        "circulo": (0.42, 0.20, 0.68, 0.29),
    },
    {
        "arquivo": "erro-1-marcas-da-biblioteca-p7.png",
        "titulo": "Erro 1 (pequeno) — a marca a lápis da biblioteca saiu pela metade",
        "linha": "Obres de Ramon Lull, vol. 3 — página 7 do PDF ('Als suscriptors'); sem corte, Tirar o fundo, Margens iguais",
        "azul": "No scan: a marca a lápis da biblioteca no pé ('BQ 6717 .A3 1906'), inteira",
        "laranja": "No PDF: a marca saiu clara e falhada ('BQ', '.A3' e pedaços); o texto do livro está inteiro",
        "pagina": 7,
        "perto_orig": (0.25, 0.80, 0.80, 1.0),
        "perto_edit": (0.30, 0.80, 0.75, 0.98),
        "circulo": (0.37, 0.84, 0.49, 0.975),
    },
    {
        "arquivo": "erro-2-fio-da-beirada-p276.png",
        "titulo": "Erro 2 (pequeno) — ficou um fio fino da beirada da folha",
        "linha": "Obres de Ramon Lull, vol. 3 — página 276 do PDF (a última página do índice); sem corte, Tirar o fundo, Margens iguais",
        "azul": "No scan: a beirada da folha, cinza, à direita, do meio para baixo",
        "laranja": "No PDF: a beirada virou um fio fino cinza de uns 6 cm na margem direita; o índice está inteiro",
        "pagina": 276,
        "perto_orig": (0.75, 0.55, 1.0, 1.0),
        "perto_edit": (0.80, 0.60, 1.0, 1.0),
        "circulo": (0.885, 0.64, 0.955, 0.99),
    },
]


def fonte(tam):
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", tam)
    except OSError:
        return ImageFont.load_default()


def fonte_negrito(tam):
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", tam)
    except OSError:
        return fonte(tam)


def render(doc, n, dpi, clip=None):
    p = doc[n - 1]
    if clip:
        r = p.rect
        x0, y0, x1, y1 = clip
        clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
    pix = p.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def faixa(cor, titulo, frase, inteira, perto, circulo_inteira=None, circulo_perto=None, largura=1400):
    """Uma faixa: título colorido, a frase, a página inteira à esquerda e o pedaço de perto à direita. A faixa tem a
    largura dada (todas as faixas de um print iguais), para o título e a frase não saírem cortados."""
    h = max(inteira.height, perto.height)
    W = max(inteira.width + perto.width + 60, largura)
    im = Image.new("RGB", (W, h + 110), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 70), fill=cor)
    d.text((16, 8), titulo, fill=(255, 255, 255), font=fonte_negrito(34))
    d.text((16, 76), frase, fill=(20, 20, 20), font=fonte(24))
    y = 110
    im.paste(inteira, (20, y))
    d.rectangle((20, y, 20 + inteira.width, y + inteira.height), outline=(120, 120, 120), width=2)
    im.paste(perto, (inteira.width + 40, y))
    d.rectangle((inteira.width + 40, y, inteira.width + 40 + perto.width, y + perto.height), outline=(120, 120, 120),
                width=2)
    for c, dx, base in ((circulo_inteira, 20, inteira), (circulo_perto, inteira.width + 40, perto)):
        if c:
            x0, y0, x1, y1 = c
            d.ellipse((dx + x0 * base.width - 8, y + y0 * base.height - 8, dx + x1 * base.width + 8,
                       y + y1 * base.height + 8), outline=VERMELHO, width=5)
    return im


def main(orig, edit, lig_csv, saida):
    lig = {int(r["editado"]): int(r["original"]) for r in csv.DictReader(open(lig_csv, encoding="utf-8"))}
    od, ed = fitz.open(orig), fitz.open(edit)
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    for e in ERROS:
        n = e["pagina"]
        j = lig[n]
        oi, ei = render(od, j, 50), render(ed, n, 50)
        op, ep = render(od, j, 150, e["perto_orig"]), render(ed, n, 150, e["perto_edit"])
        # o círculo é dado em frações da página editada; no pedaço de perto, converte para frações do pedaço
        cx0, cy0, cx1, cy1 = e["circulo"]
        px0, py0, px1, py1 = e["perto_edit"]
        cp = ((cx0 - px0) / (px1 - px0), (cy0 - py0) / (py1 - py0), (cx1 - px0) / (px1 - px0),
              (cy1 - py0) / (py1 - py0))
        fa = faixa(AZUL, f"ORIGINAL (o scan) — página {j} do arquivo", e["azul"], oi, op)
        fl = faixa(LARANJA, f"EDITADO (o PDF gravado) — página {n}", e["laranja"], ei, ep, e["circulo"], cp)
        W = max(fa.width, fl.width)
        topo = Image.new("RGB", (W, 100), (255, 255, 255))
        d = ImageDraw.Draw(topo)
        d.text((16, 6), e["titulo"], fill=(0, 0, 0), font=fonte_negrito(36))
        d.text((16, 56), e["linha"], fill=(60, 60, 60), font=fonte(22))
        tela = Image.new("RGB", (W, topo.height + fa.height + fl.height + 20), (255, 255, 255))
        tela.paste(topo, (0, 0))
        tela.paste(fa, (0, topo.height))
        tela.paste(fl, (0, topo.height + fa.height + 20))
        tela.save(saida / e["arquivo"])
        print(e["arquivo"], tela.size)


if __name__ == "__main__":
    main(*sys.argv[1:5])
