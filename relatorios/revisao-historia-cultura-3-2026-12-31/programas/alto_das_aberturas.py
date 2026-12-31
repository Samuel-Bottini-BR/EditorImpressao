"""Quanto a abertura de cada capitulo ficou mais alta que a pagina de frente: a distancia, em pe, entre a primeira linha impressa das duas
paginas do livro aberto (aqui: a abertura e a impar seguinte, medidas a partir do alto do papel, onde a sombra da dobra comeca), no scan e no PDF. O ponto da primeira linha e achado no PDF (primeira faixa com 2 ou mais letras) e levado ao scan
pelo encaixe do o_que_sumiu.py, para medir a MESMA linha nos dois. So le. Uso: python alto_das_aberturas.py <pasta com o.pdf e e.pdf>
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import cinza, encaixe
ABERTURAS = [9, 23, 33, 37, 53, 67, 81, 85, 101, 109, 115, 119, 127, 133, 139, 165, 173, 179, 183, 191, 197]
VIZINHA = 2   # neste livro dez comecos de capitulo ficam de frente para pagina em branco: comparo com o cabecalho da pagina impar seguinte


def papel(o, n):
    """O alto do papel no scan: onde a sombra preta da dobra comeca, em mm."""
    g = cinza(o[onde(n)[0] - 1]); w = g.shape[1]; return float(np.where((g[:, int(w * .42):int(w * .62)] < 128).mean(1) > .015)[0][0]) * 25.4 / 150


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
        v = n + VIZINHA
        try: a, b = primeira(o, e, n), primeira(o, e, v); pa, pb = papel(o, n), papel(o, v); a, b = (a[0], a[1] - pa), (b[0], b[1] - pb); print(n, "PDF", a[0], "vizinha", v, b[0], "| no scan", round(a[1] - b[1], 1), "no PDF", round(a[0] - b[0], 1), "| subiu", round(a[1] - b[1] - a[0] + b[0], 1))
        except Exception as x: print(n, "sem medida", repr(x))
