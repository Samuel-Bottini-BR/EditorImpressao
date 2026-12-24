"""Monta, para cada página do PDF editado, uma imagem com a página do original à esquerda e a página editada à direita,
na mesma escala (mesmos pontos por polegada nos dois), para olhar uma por uma. Versão para livro de uma página por
folha (tipo A, Obres de Ramon Lull), feita a partir do `lado_a_lado.py` dos revisores dos tomos 1 e 3 (que corta a folha
ao meio). A página do original de cada página editada vem da ligação feita por `ligar_paginas.py` (arquivo .csv).

A página editada vai com um fio cinza em volta, para se ver a beirada dela. Só lê os PDFs; grava só na pasta de saída.

Uso: python lado_a_lado_uma_por_folha.py <original.pdf> <editado.pdf> <ligacao.csv> <pasta-saida>
        [--dpi 110] [--de N] [--ate M]
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont


def fonte(tam=18):
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", tam)
    except OSError:
        return ImageFont.load_default()


def render(doc, n, dpi):
    pix = doc[n - 1].get_pixmap(dpi=dpi, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def main(argv):
    orig_pdf, edit_pdf, lig_csv, saida = argv[:4]
    opt = {"--dpi": 110, "--de": 1, "--ate": 10**6}
    for k in opt:
        if k in argv:
            opt[k] = int(argv[argv.index(k) + 1])
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    lig = {int(r["editado"]): int(r["original"]) for r in csv.DictReader(open(lig_csv, encoding="utf-8"))}
    od, ed = fitz.open(orig_pdf), fitz.open(edit_pdf)
    dpi = opt["--dpi"]
    f = fonte(18)
    for n in range(opt["--de"], min(opt["--ate"], ed.page_count) + 1):
        j = lig[n]
        o = render(od, j, dpi)
        e = render(ed, n, dpi)
        e2 = Image.new("RGB", (e.width + 4, e.height + 4), (150, 150, 150))
        e2.paste(e, (2, 2))
        alt = max(o.height, e2.height) + 30
        tela = Image.new("RGB", (o.width + e2.width + 30, alt), (90, 90, 90))
        tela.paste(o, (0, 30))
        tela.paste(e2, (o.width + 30, 30))
        d = ImageDraw.Draw(tela)
        d.text((6, 4), f"ORIGINAL p. {j}", fill=(255, 255, 160), font=f)
        d.text((o.width + 34, 4), f"EDITADO p. {n}", fill=(160, 255, 160), font=f)
        tela.save(saida / f"p{n:03d}.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
