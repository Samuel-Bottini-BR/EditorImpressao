"""Procura folhas do scan fotografadas duas vezes: compara cada folha do livro ORIGINAL com as duas seguintes.

POR QUE EXISTE. O revisor do "Aristóteles e as mutações" (24/12) achou quatro folhas fotografadas duas vezes (3, 32, 34
e 45) que saíram como páginas repetidas no PDF; a numeração impressa lida no PDF editado não pegou. A ordem da
continuação 2 manda "compare cada folha com as vizinhas, além da numeração impressa".

Uso: python folhas_repetidas.py <original.pdf> [limiar=0.3]
Como: cada folha vira uma miniatura cinza de 480 pontos de largura, só com o detalhe (a miniatura menos ela mesma
borrada: a sombra da lombada e o tom do papel saem da conta); a folha i e as folhas i+1 e i+2 se comparam pela
"correlação de fase" do OpenCV (`cv2.phaseCorrelate`), que acha o deslocamento entre as duas e diz, de 0 a 1, quão forte
é o pico: duas fotos da mesma folha (mesmo um pouco deslocadas) dão um pico forte; duas folhas de texto diferentes, mesmo
com as linhas no mesmo lugar, dão pico fraco.
Aferido no "Aristóteles e as mutações" (as quatro folhas do revisor): os quatro pares repetidos deram 0,85 a 0,96; o
par diferente mais alto do livro, 0,12; no "Tratado de simbólica" uma repetida deu só 0,42 (por isso o limiar 0,3). Diz os pares acima do limiar e os 6 mais altos. É triagem: cada par apontado se
abre de olho (duas folhas em branco também podem dar alto).
Só lê o PDF.
"""

from __future__ import annotations

import sys

import cv2
import fitz
import numpy as np


def miniatura(doc: fitz.Document, i: int, largura: int = 480) -> np.ndarray:
    pix = doc[i].get_pixmap(dpi=60, colorspace=fitz.csGRAY, alpha=False)
    g = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width).astype(np.float32)
    g = cv2.resize(g, (largura, max(1, round(g.shape[0] * largura / g.shape[1]))), interpolation=cv2.INTER_AREA)
    return g - cv2.GaussianBlur(g, (0, 0), 4)


def pico(a: np.ndarray, b: np.ndarray) -> float:
    h = min(a.shape[0], b.shape[0])
    a, b = a[:h], b[:h]
    janela = cv2.createHanningWindow((a.shape[1], h), cv2.CV_32F)
    _, resposta = cv2.phaseCorrelate(a, b, janela)
    return float(resposta)


def main() -> int:
    caminho = sys.argv[1]
    limiar = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
    doc = fitz.open(caminho)
    mini = [miniatura(doc, i) for i in range(doc.page_count)]
    pares = []
    for i in range(len(mini)):
        for d in (1, 2):
            if i + d < len(mini):
                pares.append((pico(mini[i], mini[i + d]), i + 1, i + 1 + d))
    altos = sorted((p for p in pares if p[0] >= limiar), key=lambda p: -p[0])
    print(f"{caminho}: {doc.page_count} folhas; {len(altos)} pares de folhas vizinhas com pico >= {limiar}"
          + (": " + ", ".join(f"{a}-{b} {c:.2f}" for c, a, b in altos) if altos else ""))
    print("os 6 mais altos:", ", ".join(f"{a}-{b} {c:.2f}" for c, a, b in sorted(pares, key=lambda p: -p[0])[:6]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
