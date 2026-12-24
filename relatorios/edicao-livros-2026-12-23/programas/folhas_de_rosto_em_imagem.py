"""Monta imagens com as primeiras páginas de vários livros, para ler a olho a obra, o volume e o tomo (D-1106).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/folhas_de_rosto_em_imagem.py <saida.png> <ID>:<p1,p2,...> ...

Exemplo: `... saida_edicao3b/rostos/r1.png MFS-023:1,2,3 MFS-024:1,2,3`. Cada livro vira uma linha da imagem, com as
páginas pedidas lado a lado (número da página do PDF em cima) e o ID e o título da planilha à esquerda. Serve para os
livros sem camada de texto (os xerox do Mário, os impressos antigos do Lúlio em tons), onde só a imagem diz o volume.

Só lê os livros (fitz.open). Grava só a imagem pedida. Seguro mudar: a altura da linha. Arriscado: nada.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
ALTURA = 520      # altura de cada página na imagem, em pontos
ROTULO = 260      # largura da coluna do rótulo


def _fonte(tamanho: int):
    for nome in ("arial.ttf", "segoeui.ttf"):
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    return ImageFont.load_default()


def pagina(doc: fitz.Document, i: int) -> Image.Image:
    """A página i (começando em 0) desenhada com a altura ALTURA, como sai na tela do leitor de PDF."""
    p = doc[i]
    zoom = ALTURA / p.rect.height
    pix = p.get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=fitz.csRGB)
    return Image.frombytes("RGB", (pix.w, pix.h), pix.samples)


def main(argv: list[str]) -> int:
    saida = Path(argv[0])
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    linhas = []
    for pedido in argv[1:]:
        ident, paginas = pedido.split(":")
        r = regs[ident]
        with fitz.open(r["caminho"]) as doc:
            imgs = [(n, pagina(doc, n - 1)) for n in map(int, paginas.split(",")) if 0 < n <= doc.page_count]
        linhas.append((ident, r["titulo"], imgs))
    largura = ROTULO + max(sum(im.width + 12 for _, im in imgs) for _, _, imgs in linhas)
    altura = len(linhas) * (ALTURA + 40) + 10
    tela = Image.new("RGB", (largura, altura), "white")
    d = ImageDraw.Draw(tela)
    f, fp = _fonte(22), _fonte(18)
    y = 10
    for ident, titulo, imgs in linhas:
        d.text((8, y + 30), ident, fill="black", font=f)
        palavras, linha, ty = titulo.split(), "", y + 64
        for w in palavras:  # quebra o título em linhas curtas
            if len(linha) + len(w) > 22:
                d.text((8, ty), linha, fill="black", font=fp); ty += 22; linha = ""
            linha += w + " "
        d.text((8, ty), linha, fill="black", font=fp)
        x = ROTULO
        for n, im in imgs:
            d.text((x, y), f"página {n}", fill="red", font=fp)
            tela.paste(im, (x, y + 24))
            x += im.width + 12
        y += ALTURA + 40
    saida.parent.mkdir(parents=True, exist_ok=True)
    tela.save(saida)
    print(saida, tela.size)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
