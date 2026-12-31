"""Mede o fio da lombada em TODAS as páginas de um PDF editado: a maior sequência de tinta em pé perto da beirada.

POR QUE EXISTE. A `riscas.py` só conta preto forte (abaixo de 90) e deixou passar fio fino e cinza: o revisor do
"Aristóteles e as mutações" (24/12) achou o fio em 14 páginas fora da lista de quem editou. A ordem da continuação 2:
"meça o fio em todas as páginas: a maior sequência de tinta em pé perto da beirada".

Uso: python fio.py <pdf> [cm_minimo=1.5] [faixa=0.12]
Como: cada página a 120 pontos por polegada, em cinza; "tinta" = mais escuro que 170 (pega o fio cinza). Em cada coluna
das duas faixas da beirada (os 12% da esquerda e da direita), o maior trecho seguido de tinta. Letra não passa de uns
6 mm seguidos em pé; um fio de lombada passa de 1,5 cm. Diz cada página com fio, o lado e o comprimento, e no fim a
lista das páginas (para o registro). É triagem: as páginas se olham de olho (um fio do próprio livro, como a moldura de
uma tabela perto da beirada, também conta).
Só lê o PDF.
"""

from __future__ import annotations

import sys

import fitz
import numpy as np


def maior_trecho_por_coluna(b: np.ndarray) -> np.ndarray:
    melhor = np.zeros(b.shape[1], dtype=np.int32)
    atual = np.zeros(b.shape[1], dtype=np.int32)
    for linha in b:
        atual = np.where(linha, atual + 1, 0)
        melhor = np.maximum(melhor, atual)
    return melhor


def main() -> int:
    caminho = sys.argv[1]
    minimo_cm = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
    faixa = float(sys.argv[3]) if len(sys.argv) > 3 else 0.12
    dpi = 120
    doc = fitz.open(caminho)
    com_fio = []
    for i in range(doc.page_count):
        pix = doc[i].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False)
        g = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
        w = g.shape[1]
        k = max(1, int(w * faixa))
        lados = {}
        for nome, pedaco in (("esquerda", g[:, :k]), ("direita", g[:, w - k:])):
            cm = maior_trecho_por_coluna(pedaco < 170).max() / dpi * 2.54
            if cm >= minimo_cm:
                lados[nome] = round(float(cm), 1)
        if lados:
            com_fio.append((i + 1, lados))
    print(f"{caminho}: {len(com_fio)} de {doc.page_count} páginas com fio de {minimo_cm} cm ou mais perto da beirada")
    for n, l in com_fio:
        print(f"  p. {n}: " + ", ".join(f"{k} {v} cm" for k, v in l.items()))
    print("LISTA:", ", ".join(str(n) for n, _ in com_fio))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
