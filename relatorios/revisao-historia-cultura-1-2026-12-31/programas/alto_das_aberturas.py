"""Quanto a abertura de cada capitulo ficou mais alta que a pagina de frente: a distancia, em pe, entre a primeira linha impressa das duas
paginas do livro aberto, no scan e no PDF. O ponto da primeira linha e achado no PDF (primeira faixa com 2 ou mais letras) e levado ao scan
pelo encaixe do o_que_sumiu.py, para medir a MESMA linha nos dois. So le. Uso: python alto_das_aberturas.py <pasta com o.pdf e e.pdf>
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import cinza, encaixe
ABERTURAS = [24, 26, 29, 32, 38, 41, 43, 47, 49, 53, 55, 60, 61, 65, 71, 76, 79, 81, 83, 87, 95, 98, 99, 101, 105, 107, 113, 118, 121, 125, 131, 133, 138, 144, 149, 151, 154, 156, 159, 162, 165, 171, 175, 179, 183, 189, 193, 198, 203, 208]


def primeira(o, e, n):
    """(alto no PDF, alto no scan) da primeira linha impressa, em mm. Letra: 1,2 a 5 mm de altura; linha: 2 letras ou mais na mesma altura."""
    ed = cinza(e[n - 1]); k = 25.4 / 150; _, _, s, c = cv2.connectedComponentsWithStats((ed < 128).astype(np.uint8))
    q = [(a[1] * k, c[i + 1]) for i, a in enumerate(s[1:]) if 1.2 < a[3] * k < 5 and .3 < a[2] * k < 8 and a[4] > 12]
    q.sort(key=lambda t: t[0]); y, p = next((y, p) for j, (y, p) in enumerate(q) if sum(abs(z - y) < .8 for z, _ in q) >= 2)
    f, l = onde(n); M, _ = encaixe(ed, cinza(o[f - 1], metade(o[f - 1], l)))
    return round(y, 1), round(float((M @ np.array([ed.shape[1] / 2, y / k, 1]))[1]) * k, 1)


if __name__ == "__main__":
    o, e = fitz.open(sys.argv[1] + "/o.pdf"), fitz.open(sys.argv[1] + "/e.pdf")
    for n in ABERTURAS:
        v = n + 1 if n % 2 == 0 else n - 1
        try: a, b = primeira(o, e, n), primeira(o, e, v); print(n, "PDF", a[0], "frente", v, b[0], "| no scan", round(a[1] - b[1], 1), "no PDF", round(a[0] - b[0], 1), "| subiu", round(a[1] - b[1] - a[0] + b[0], 1))
        except Exception as x: print(n, "sem medida", repr(x))
