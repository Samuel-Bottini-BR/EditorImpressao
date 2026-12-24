"""Mostra de perto o mesmo pedaço de várias páginas, original em cima e editado embaixo, para conferir um detalhe que
na imagem inteira não se decide (o fio fino sob o cabeçalho, um pontinho na margem, uma marca na beirada).

O pedaço se diz em frações da página (0 a 1), separadamente para o original e para o editado, porque o editado tem a
margem branca em volta e a página do original fica no meio dele. Só lê os PDFs; grava uma imagem só.

Uso: python recorte_de_perto.py <original.pdf> <editado.pdf> <ligacao.csv> <saida.png> <páginas do editado, vírgula>
        <x0,y0,x1,y1 no original> <x0,y0,x1,y1 no editado> [--dpi 200]
"""
import csv
import sys

import fitz
from PIL import Image, ImageDraw, ImageFont


def recorte(doc, n, caixa, dpi):
    p = doc[n - 1]
    r = p.rect
    x0, y0, x1, y1 = caixa
    clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
    pix = p.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def main(argv):
    orig, edit, lig_csv, saida, pags, co, ce = argv[:7]
    dpi = int(argv[argv.index("--dpi") + 1]) if "--dpi" in argv else 200
    lig = {int(r["editado"]): int(r["original"]) for r in csv.DictReader(open(lig_csv, encoding="utf-8"))}
    od, ed = fitz.open(orig), fitz.open(edit)
    co = [float(x) for x in co.split(",")]
    ce = [float(x) for x in ce.split(",")]
    try:
        f = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 18)
    except OSError:
        f = ImageFont.load_default()
    blocos = []
    for n in [int(x) for x in pags.split(",")]:
        o = recorte(od, lig[n], co, dpi)
        e = recorte(ed, n, ce, dpi)
        w = max(o.width, e.width)
        b = Image.new("RGB", (w, o.height + e.height + 50), (90, 90, 90))
        d = ImageDraw.Draw(b)
        d.text((4, 2), f"ORIGINAL p. {lig[n]}", fill=(255, 255, 160), font=f)
        b.paste(o, (0, 24))
        d.text((4, 26 + o.height), f"EDITADO p. {n}", fill=(160, 255, 160), font=f)
        b.paste(e, (0, 50 + o.height))
        blocos.append(b)
    W = max(b.width for b in blocos)
    H = sum(b.height for b in blocos) + 8 * len(blocos)
    tela = Image.new("RGB", (W, H), (40, 40, 40))
    y = 0
    for b in blocos:
        tela.paste(b, (0, y))
        y += b.height + 8
    tela.save(saida)


if __name__ == "__main__":
    main(sys.argv[1:])
