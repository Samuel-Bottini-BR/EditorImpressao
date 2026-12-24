"""Monta, para cada página, uma imagem com a metade do scan à esquerda, a página da versão "com o fio" no meio e, quando
a versão "fio tirado à mão" é diferente, essa página à direita; quando é igual ponto a ponto, a imagem diz isso.
Adaptado do lado_a_lado.py dos revisores da Filosofia Concreta (24/12/2026). Só lê os PDFs.

Regra deste livro: a página N do PDF é a metade N + 1 do scan (folha (N+2)//2; esquerda quando N+1 é ímpar), porque só
a metade em branco da folha 1 saiu. A metade do scan vai com 6% a mais para o lado da lombada.

Uso: python lado_a_lado_duas_versoes.py <original.pdf> <com_fio.pdf> <fio_tirado.pdf> <pasta> [--dpi 90] [--de N] [--ate M]
"""
import sys
from pathlib import Path

import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def fonte(t=18):
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", t)
    except OSError:
        return ImageFont.load_default()


def render(doc, i, dpi):
    p = doc[i].get_pixmap(dpi=dpi, alpha=False)
    return Image.frombytes("RGB", (p.width, p.height), p.samples)


def metade(od, h, dpi, cache):
    folha = (h + 1) // 2
    if folha not in cache:
        cache.clear()
        cache[folha] = render(od, folha - 1, dpi)
    im = cache[folha]
    w, alt = im.size
    extra = int(w * 0.06)
    if h % 2 == 1:
        return im.crop((0, 0, w // 2 + extra, alt)), folha, "esquerda"
    return im.crop((w // 2 - extra, 0, w, alt)), folha, "direita"


def moldura(e):
    e2 = Image.new("RGB", (e.width + 4, e.height + 4), (150, 150, 150))
    e2.paste(e, (2, 2))
    return e2


def main(argv):
    o_pdf, a_pdf, b_pdf, saida = argv[:4]
    opt = {"--dpi": 90, "--de": 1, "--ate": 10**6}
    for k in opt:
        if k in argv:
            opt[k] = int(argv[argv.index(k) + 1])
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    od, da, db = fitz.open(o_pdf), fitz.open(a_pdf), fitz.open(b_pdf)
    dpi = opt["--dpi"]
    cache = {}
    f = fonte(18)
    for n in range(opt["--de"], min(opt["--ate"], da.page_count) + 1):
        o, folha, lado = metade(od, n + 1, dpi, cache)
        ea = render(da, n - 1, dpi)
        eb = render(db, n - 1, dpi)
        igual = ea.size == eb.size and int((np.abs(np.asarray(ea, int) - np.asarray(eb, int)) > 40).sum()) == 0
        paineis = [(o, f"ORIGINAL folha {folha}, metade {lado}", (255, 255, 160)),
                   (moldura(ea), f"COM O FIO p. {n} ({ea.width}x{ea.height})", (160, 255, 160))]
        if not igual:
            paineis.append((moldura(eb), f"FIO TIRADO p. {n} ({eb.width}x{eb.height})", (255, 190, 120)))
        alt = max(p.height for p, _, _ in paineis) + 30
        larg = sum(p.width for p, _, _ in paineis) + 30 * (len(paineis) - 1)
        tela = Image.new("RGB", (larg, alt), (90, 90, 90))
        d = ImageDraw.Draw(tela)
        x = 0
        for p, rot, cor in paineis:
            tela.paste(p, (x, 30 + (alt - 30 - p.height) // 2))
            d.text((x + 4, 4), rot, fill=cor, font=f)
            x += p.width + 30
        if igual:
            d.text((larg - 330, alt - 26), "fio tirado: igual ponto a ponto", fill=(255, 190, 120), font=f)
        tela.save(saida / f"p{n:03d}.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
