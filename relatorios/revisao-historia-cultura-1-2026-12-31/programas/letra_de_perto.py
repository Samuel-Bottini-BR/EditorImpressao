"""Mostra um pedaço da página do scan (em cima) e o mesmo pedaço no PDF editado (embaixo), bem de perto, para ver se o programa
engrossou, afinou ou apagou letra. O pedaço é achado sozinho: o recorte do PDF é procurado no scan (encaixe de o_que_sumiu.py). Só lê.
Uso: python letra_de_perto.py <pasta com o.pdf e e.pdf> <saida.png> <pagina> <x0> <y0> <x1> <y1>   (frações da página editada)
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import cinza, encaixe


def par(o, e, n, cx):
    """(scan, editado) do mesmo pedaço, os dois na escala do editado."""
    f, l = onde(n); sc = cinza(o[f - 1], metade(o[f - 1], l)); ed = cinza(e[n - 1]); h, w = ed.shape
    M, _ = encaixe(ed, sc); x0, y0, x1, y1 = int(cx[0] * w), int(cx[1] * h), int(cx[2] * w), int(cx[3] * h)
    v = cv2.warpAffine(sc, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderValue=255)
    return v[y0:y1, x0:x1], ed[y0:y1, x0:x1]


if __name__ == "__main__":
    p, s, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); a, b = par(fitz.open(p + "/o.pdf"), fitz.open(p + "/e.pdf"), n, [float(x) for x in sys.argv[4:8]])
    k = 1500 / a.shape[1]; a, b = (cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC) for i in (a, b))
    cv2.imwrite(s, np.vstack([a, np.full((14, a.shape[1]), 110, np.uint8), b]))
