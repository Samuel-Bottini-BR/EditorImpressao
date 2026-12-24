"""Monta, para cada página do PDF editado, uma imagem com a metade da folha original à esquerda e a página editada à
direita, na mesma escala (o programa não muda o tamanho da letra), para olhar uma por uma.

Uso (da pasta da cópia de trabalho):
    python relatorios/revisao-filosofia-concreta-3-2026-12-24/programas/lado_a_lado.py <original.pdf> <editado.pdf>
        <pasta-saida> [--dpi 100] [--de N] [--ate M] [--desloc K]

Como acha a metade original de cada página: o livro de duas páginas por folha (tipo D) vira, metade por metade, a lista
folha 1 esquerda, folha 1 direita, folha 2 esquerda... A página editada N é a metade N + K dessa lista (K = `--desloc`,
1 neste livro, porque a metade em branco da primeira folha foi tirada). Se a página não bater (o editado tirou outra
página), a imagem mostra e a conta se refaz com outro K a partir dali.

A metade original vai com 6% a mais para o lado da lombada, para se ver o que ficou de fora junto do corte. A página
editada vai com um fio cinza em volta, para se ver a beirada dela. Só lê os PDFs; não grava nada fora da pasta de saída.
"""

from __future__ import annotations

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


def metade(orig_doc, h, dpi, cache):
    """A metade h (1 = folha 1 esquerda) da lista de metades, com 6% a mais para o lado da lombada."""
    folha = (h + 1) // 2
    if folha not in cache:
        cache.clear()
        cache[folha] = render(orig_doc, folha, dpi)
    im = cache[folha]
    w, alt = im.size
    extra = int(w * 0.06)
    if h % 2 == 1:
        return im.crop((0, 0, w // 2 + extra, alt)), folha, "esquerda"
    return im.crop((w // 2 - extra, 0, w, alt)), folha, "direita"


def main(argv):
    orig_pdf, edit_pdf, saida = argv[:3]
    opt = {"--dpi": 100, "--de": 1, "--ate": 10**6, "--desloc": 1}
    for k in opt:
        if k in argv:
            opt[k] = int(argv[argv.index(k) + 1])
    saida = Path(saida)
    saida.mkdir(parents=True, exist_ok=True)
    od, ed = fitz.open(orig_pdf), fitz.open(edit_pdf)
    dpi = opt["--dpi"]
    cache = {}
    f = fonte(18)
    for n in range(opt["--de"], min(opt["--ate"], ed.page_count) + 1):
        h = n + opt["--desloc"]
        if (h + 1) // 2 > od.page_count:
            break
        o, folha, lado = metade(od, h, dpi, cache)
        e = render(ed, n, dpi)
        e2 = Image.new("RGB", (e.width + 4, e.height + 4), (150, 150, 150))
        e2.paste(e, (2, 2))
        alt = max(o.height, e2.height) + 30
        tela = Image.new("RGB", (o.width + e2.width + 30, alt), (90, 90, 90))
        tela.paste(o, (0, 30))
        tela.paste(e2, (o.width + 30, 30 + (o.height - e2.height) // 2))
        d = ImageDraw.Draw(tela)
        d.text((6, 4), f"ORIGINAL folha {folha}, metade {lado}", fill=(255, 255, 160), font=f)
        d.text((o.width + 34, 4), f"EDITADO p. {n}  ({e.width}x{e.height})", fill=(160, 255, 160), font=f)
        tela.save(saida / f"p{n:03d}.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
