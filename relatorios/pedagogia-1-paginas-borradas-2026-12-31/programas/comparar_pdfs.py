"""Compara dois PDFs do mesmo livro, página por página: o número de páginas, o tamanho de cada uma e a imagem inteira, no
tamanho em que ela está dentro do PDF (nada é reduzido).

POR QUE EXISTE (continuação 3, item 1): o livro de prova tem de sair da cópia única do programa igual ao que já está em
D:\\Livros para imprimir. Só lê os dois arquivos.

Uso: python comparar_pdfs.py <pdf 1> <pdf 2>
Diz as páginas diferentes, com quantos pontos mudaram. Sai 0 se todas forem iguais ponto por ponto.
"""
from __future__ import annotations

import sys

import fitz
import numpy as np


def imagem(doc, n):
    """A página n desenhada no número de pontos da imagem que ela carrega (cinza ou cor)."""
    pg = doc[n]
    ims = pg.get_images(full=True)
    lado = max([i[2] for i in ims], default=0)
    escala = lado / pg.rect.width if lado else 1.0
    px = pg.get_pixmap(matrix=fitz.Matrix(escala, escala))
    return np.frombuffer(px.samples, np.uint8).reshape(px.h, px.w, px.n), (round(pg.rect.width, 2), round(pg.rect.height, 2)), len(ims)


def main(a: str, b: str) -> int:
    d1, d2 = fitz.open(a), fitz.open(b)
    print("páginas:", len(d1), len(d2))
    ruins = []
    if len(d1) != len(d2):
        ruins.append("número de páginas")
    for n in range(min(len(d1), len(d2))):
        i1, t1, k1 = imagem(d1, n)
        i2, t2, k2 = imagem(d2, n)
        if t1 != t2 or i1.shape != i2.shape or k1 != k2:
            ruins.append(n + 1)
            print(f"p. {n + 1}: tamanho {t1} {i1.shape} / {t2} {i2.shape}; imagens {k1}/{k2}")
            continue
        dif = int(np.count_nonzero(np.any(i1 != i2, axis=2)))
        if dif:
            ruins.append(n + 1)
            print(f"p. {n + 1}: {dif} pontos diferentes de {i1.shape[0] * i1.shape[1]}")
    print("diferentes:", len(ruins), ruins if ruins else "nenhuma; os dois PDFs têm as mesmas páginas, ponto por ponto")
    return 1 if ruins else 0


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:3]))
