"""Procura riscas pretas compridas (a sombra da lombada, a beirada do xerox) nas páginas de um PDF final.

Uso: python riscas.py <pdf> [cm_minimo=2.0]

Em cada página (a 100 pontos por polegada), cada coluna e cada linha: o maior trecho seguido de pontos pretos. Letra
nunca passa de uns 6 mm seguidos; uma risca de lombada passa de 2 cm. Diz as páginas com risca, onde (esquerda, direita,
em cima, embaixo, no meio) e o comprimento. É triagem: cada página apontada se olha a olho.
"""

from __future__ import annotations

import sys

import fitz
import numpy as np


def maior_trecho(binario: np.ndarray, eixo: int) -> np.ndarray:
    """Para cada coluna (eixo=0) ou linha (eixo=1), o maior trecho seguido de True."""
    b = binario if eixo == 0 else binario.T
    melhor = np.zeros(b.shape[1], dtype=np.int32)
    atual = np.zeros(b.shape[1], dtype=np.int32)
    for linha in b:
        atual = np.where(linha, atual + 1, 0)
        melhor = np.maximum(melhor, atual)
    return melhor


def main() -> int:
    caminho = sys.argv[1]
    minimo_cm = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    dpi = 100
    minimo = int(minimo_cm / 2.54 * dpi)
    doc = fitz.open(caminho)
    achadas = []
    for i in range(doc.page_count):
        pix = doc[i].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False)
        g = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
        preto = g < 90
        h, w = g.shape
        col = maior_trecho(preto, 0)
        lin = maior_trecho(preto, 1)
        riscas = []
        for x in np.where(col >= minimo)[0]:
            lado = "esquerda" if x < w * 0.15 else "direita" if x > w * 0.85 else "meio"
            riscas.append(("vertical", lado, round(col[x] / dpi * 2.54, 1)))
        for y in np.where(lin >= minimo)[0]:
            lado = "em cima" if y < h * 0.15 else "embaixo" if y > h * 0.85 else "meio"
            riscas.append(("horizontal", lado, round(lin[y] / dpi * 2.54, 1)))
        if riscas:
            resumo = {}
            for tipo, lado, cm in riscas:
                k = f"{tipo} {lado}"
                resumo[k] = max(resumo.get(k, 0), cm)
            achadas.append((i + 1, resumo))
    print(f"{caminho}: {len(achadas)} páginas com risca de {minimo_cm} cm ou mais")
    for n, r in achadas:
        print(f"  p. {n}: " + ", ".join(f"{k} {v} cm" for k, v in r.items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
