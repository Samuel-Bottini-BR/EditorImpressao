"""Confere um PDF que o programa gerou: quantas páginas, o tamanho delas e quais saíram com o papel amarelo ou escuro.

Uso: python conferir_pdf.py <pdf-final> [esperadas]

Para cada página, numa miniatura de 50 pontos por polegada: a cor do papel (mediana dos 40% de pontos mais claros,
em LAB) e a fração de tinta. Marca "AMARELA" quando o papel tem b* acima de 6 (amarelado visível) ou L abaixo de 90
(cinza): a impressora pinta esse tom (queixa do Kaique, estudo). Também lista as páginas quase vazias (tinta abaixo de
0,2%), para conferir se são as deixadas em branco de propósito. Só lê o PDF.

Isto é uma triagem: ela aponta páginas para OLHAR; o veredito é de olho, página por página.
"""

from __future__ import annotations

import sys

import cv2
import fitz
import numpy as np


def main() -> int:
    caminho = sys.argv[1]
    esperadas = int(sys.argv[2]) if len(sys.argv) > 2 else None
    doc = fitz.open(caminho)
    n = doc.page_count
    print(f"{caminho}: {n} páginas" + (f" (esperadas {esperadas}: {'CERTO' if n == esperadas else 'DIFERENTE'})"
                                        if esperadas else ""))
    tamanhos = {}
    amarelas, vazias = [], []
    for i in range(n):
        pg = doc[i]
        tam = (round(pg.rect.width / 72 * 2.54, 1), round(pg.rect.height / 72 * 2.54, 1))
        tamanhos.setdefault(tam, []).append(i + 1)
        pix = pg.get_pixmap(dpi=50, colorspace=fitz.csRGB, alpha=False)
        rgb = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3)
        lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
        L = lab[..., 0] * 100 / 255
        b = lab[..., 2] - 128
        claro = L >= np.percentile(L, 60)
        papel_L, papel_b = float(np.median(L[claro])), float(np.median(b[claro]))
        tinta = float((L < 50).mean())
        if papel_b > 6 or papel_L < 90:
            amarelas.append((i + 1, round(papel_L, 1), round(papel_b, 1)))
        if tinta < 0.002:
            vazias.append(i + 1)
    print("tamanhos (cm):", {k: (len(v), v[:6]) for k, v in tamanhos.items()})
    print(f"papel amarelo ou cinza ({len(amarelas)}):", amarelas)
    print(f"quase vazias ({len(vazias)}):", vazias)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
