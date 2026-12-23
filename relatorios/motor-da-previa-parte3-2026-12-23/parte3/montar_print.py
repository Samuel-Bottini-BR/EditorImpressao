"""Monta o print do caso do Samuel no modelo do girar (CLAUDE.md §10: uma faixa por situação, com cor e título, as
mesmas páginas na mesma ordem, o que olhar em vermelho). Lê o que print_do_caso.py tirou do programa de verdade (antes:
o código de partida; depois: esta cópia) e grava parte3/caso-paginas-12-e-13.png.

Uso: python relatorios/.../parte3/montar_print.py <pasta do antes> <pasta do depois>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
PAGINAS = list(range(10, 16))
ALTURA = 300
FONTE = "C:/Windows/Fonts/segoeui.ttf"
NEGRITO = "C:/Windows/Fonts/segoeuib.ttf"
AZUL, VERDE, CINZA, VERMELHO = (37, 99, 235), (22, 163, 74), (90, 90, 90), (220, 38, 38)


def _fonte(tamanho: int, negrito: bool = False):
    return ImageFont.truetype(NEGRITO if negrito else FONTE, tamanho)


def _abrir(caminho: Path):
    if not caminho.exists():
        return None
    img = Image.open(caminho).convert("RGB")
    return img.resize((round(img.width * ALTURA / img.height), ALTURA), Image.LANCZOS)


def _faixa(titulo: str, frase: str, cor, imagens: dict, largura: int) -> Image.Image:
    lugar = 230
    faixa = Image.new("RGB", (largura, ALTURA + 150), "white")
    d = ImageDraw.Draw(faixa)
    d.rectangle([0, 0, largura, 56], fill=cor)
    d.text((20, 8), titulo, fill="white", font=_fonte(30, True))
    d.text((20, 64), frase, fill=(30, 30, 30), font=_fonte(22))
    for n, pagina in enumerate(PAGINAS):
        x = 20 + n * lugar
        destaque = pagina in (12, 13)
        d.text((x + 60, 100), f"página {pagina}", fill=VERMELHO if destaque else (40, 40, 40),
               font=_fonte(22, destaque))
        img = imagens.get(pagina)
        if img is not None:
            faixa.paste(img, (x + (lugar - 20 - img.width) // 2, 135))
            if destaque:
                d.ellipse([x - 8, 131, x + lugar - 12, 135 + ALTURA + 12], outline=VERMELHO, width=5)
    return faixa


def main() -> None:
    antes, depois = Path(sys.argv[1]), Path(sys.argv[2])
    largura = 20 + len(PAGINAS) * 230
    def _br(medidas: dict) -> dict:
        return {k: (f"{v:.2f}".replace(".", ",") if isinstance(v, float) else v) for k, v in medidas.items()}

    m_antes = _br(json.loads((antes / "medidas.json").read_text(encoding="utf-8")))
    m_depois = _br(json.loads((depois / "medidas.json").read_text(encoding="utf-8")))
    topo = Image.new("RGB", (largura, 120), "white")
    d = ImageDraw.Draw(topo)
    d.text((20, 10), "\"Todas as páginas\" pelo \"escolher páginas...\" do Automático", fill=(20, 20, 20),
           font=_fonte(34, True))
    d.text((20, 62), "Na escola de Jesus (uma cópia): o Mágico pro escolhido nas páginas 12 e 13; o resto do livro como "
           "estava. Programa de verdade, escondido.", fill=(60, 60, 60), font=_fonte(22))
    faixas = [
        topo,
        _faixa("ANTES: a versão de teste de hoje",
               f"as páginas 12 e 13 aparecem sem o Mágico pro (diferença para o PDF: {m_antes['pagina 12']} e "
               f"{m_antes['pagina 13']} tons de 255)",
               AZUL, {p: _abrir(antes / f"figurinha-p{p:02d}.png") for p in PAGINAS}, largura),
        _faixa("DEPOIS: com esta mudança",
               f"as páginas 12 e 13 aparecem com o Mágico pro, iguais ao PDF (diferença: {m_depois['pagina 12']} e "
               f"{m_depois['pagina 13']} tons)",
               VERDE, {p: _abrir(depois / f"figurinha-p{p:02d}.png") for p in PAGINAS}, largura),
        _faixa("NO PDF (o mesmo nos dois)", "as páginas 12 e 13 do PDF gerado, diminuídas ao tamanho da figurinha",
               CINZA, {p: _abrir(depois / f"pdf-p{p:02d}-diminuida.png") for p in (12, 13)}, largura),
    ]
    altura = sum(f.height for f in faixas)
    final = Image.new("RGB", (largura, altura), "white")
    y = 0
    for f in faixas:
        final.paste(f, (0, y))
        y += f.height
    final.save(AQUI / "caso-paginas-12-e-13.png")
    print("ok", final.size)


if __name__ == "__main__":
    main()
