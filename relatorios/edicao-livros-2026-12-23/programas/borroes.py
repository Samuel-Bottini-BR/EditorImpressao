"""Acha os borrões pretos (mancha do papel que o Preto e branco encheu de preto) num PDF pronto: em cada página, o preto que
sobra depois de "comer" o traço das letras (abertura de 13 pontos a 300 por polegada; o traço da letra tem ~5, o do título ~11).
Uso: python borroes.py <pdf> [mínimo em pontos, de fábrica 400]   -> lista "página: pontos, onde (frações)", a maior primeiro.
Só lê. Nasceu na Ontologia (mancha de umidade, 31/12). Não enxerga borrão mais fino que a letra: olhar as folhas continua valendo."""
import sys

import cv2
import fitz
import numpy as np


def main():
    minimo = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    doc, achados = fitz.open(sys.argv[1]), []
    for i, pg in enumerate(doc):
        for im in pg.get_images(full=True)[:1]:
            pm = fitz.Pixmap(doc, im[0])
            a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width]
            t = (a < 128).astype(np.uint8)
            g = cv2.morphologyEx(t, cv2.MORPH_OPEN, np.ones((13, 13), np.uint8))
            n = int(g.sum())
            if n >= minimo:
                ys, xs = np.nonzero(g)
                achados.append((n, i + 1, [round(float(v), 2) for v in (xs.min() / pm.width, ys.min() / pm.height, xs.max() / pm.width, ys.max() / pm.height)]))
    for n, p, onde in sorted(achados, reverse=True):
        print(f"p. {p}: {n} {onde}")
    print("páginas:", len(achados), "de", doc.page_count)


if __name__ == "__main__":
    main()
