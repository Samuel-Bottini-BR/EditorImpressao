"""Quantos pontos por polegada cada página tem no original e no PDF que o programa fez (D-1181: o livro não pode sair pior
do que entrou). Só lê.

Uso: python pontos.py <original.pdf> <final.pdf> <mapa.json> <saida.json>

De cada página toma a imagem MAIS FINA que ela tem (nos livros com fundo separado há duas: o fundo grosso e a letra fina) e
divide os pontos pela largura em que a imagem é desenhada na folha. Medido em 31/12/2026 na Opera parva. É seguro mudar a
folga (2%); o que não se deve é olhar só a primeira imagem da página, que costuma ser o fundo.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import fitz


def pontos(doc: fitz.Document, pagina: int) -> int:
    """Pontos por polegada da imagem mais fina da página (0 = página sem imagem). O tamanho desenhado vem da matriz da
    imagem, para valer também na página girada."""
    maior = 0.0
    for i in doc[pagina].get_image_info():
        a, b, c, d = i["transform"][:4]
        larg = (a * a + b * b) ** 0.5
        if larg > 20:
            maior = max(maior, i["width"] / (larg / 72))
    return round(maior)


def main(orig: str, final: str, mapa: str, saida: str) -> int:
    # o mapa do m_mapa.py: uma linha por página do PDF, [página, folha do original, metade ou "branco"]
    linhas = json.loads(Path(mapa).read_text(encoding="utf-8"))
    res = []
    with fitz.open(orig) as od, fitz.open(final) as fd:
        for pdf, folha, metade in linhas:
            if metade != "branco":
                res.append({"pdf": pdf, "folha": folha, "antes": pontos(od, folha - 1), "depois": pontos(fd, pdf - 1)})
    menos = [r for r in res if r["depois"] and r["depois"] < r["antes"] * 0.98]
    Path(saida).write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    print("páginas comparadas:", len(res), "| com menos pontos que o original:", len(menos))
    print("original:", Counter(r["antes"] for r in res).most_common(6))
    print("PDF pronto:", Counter(r["depois"] for r in res).most_common(6))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:5]))
