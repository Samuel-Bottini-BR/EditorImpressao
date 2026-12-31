"""Folha de contato de um PDF: todas as páginas pequenas, numeradas, em uma ou mais imagens.

Uso: python folha_de_contato.py <pdf> <saida-sem-extensao> [por_imagem=30] [colunas=10] [altura=260]

Serve para OLHAR o livro inteiro de uma vez (o original e o PDF final), como o Kaique folheando. Só lê o PDF.
"""

from __future__ import annotations

import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont


def main() -> int:
    pdf, saida = sys.argv[1], Path(sys.argv[2])
    por_imagem = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    colunas = int(sys.argv[4]) if len(sys.argv) > 4 else 10
    altura = int(sys.argv[5]) if len(sys.argv) > 5 else 260
    doc = fitz.open(pdf)
    try:
        fonte = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 18)
    except OSError:
        fonte = ImageFont.load_default()
    n = doc.page_count
    saida.parent.mkdir(parents=True, exist_ok=True)
    feitos = []
    for ini in range(0, n, por_imagem):
        idx = list(range(ini, min(n, ini + por_imagem)))
        miniaturas = []
        for i in idx:
            pg = doc[i]
            zoom = altura / pg.rect.height
            pix = pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
            im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            miniaturas.append((i, im))
        larg = max(im.width for _, im in miniaturas) + 12
        alt = altura + 30
        linhas = (len(miniaturas) + colunas - 1) // colunas
        folha = Image.new("RGB", (larg * colunas, alt * linhas), (70, 70, 70))
        d = ImageDraw.Draw(folha)
        for k, (i, im) in enumerate(miniaturas):
            x, y = (k % colunas) * larg + 6, (k // colunas) * alt + 26
            folha.paste(im, (x, y))
            d.text((x, y - 24), f"p. {i + 1}", fill=(255, 230, 120), font=fonte)
        destino = saida.with_name(f"{saida.name}-{ini + 1:03d}-{idx[-1] + 1:03d}.png")
        folha.save(destino)
        feitos.append(str(destino))
    print("\n".join(feitos))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
