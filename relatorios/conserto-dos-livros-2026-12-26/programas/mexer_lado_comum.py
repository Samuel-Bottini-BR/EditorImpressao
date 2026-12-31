"""A folha na foto da ferramenta Cortar: a conta única usada pelo mexer_lado.py e pelo ver_corte.py."""
import numpy as np


def folha_na_tela(cor, h):
    """O retângulo da folha na foto da ferramenta, em pontos: a linha verde fica em volta dela (ou do corte à mão)."""
    verde = (cor[:, :, 1].astype(int) - cor[:, :, 2] > 40) & (cor[:, :, 1] > 150)
    cols = np.nonzero(verde.sum(axis=0) > 0.3 * cor.shape[0])[0]
    lins = np.nonzero(verde.sum(axis=1) > 0.12 * cor.shape[1])[0]
    x0, x1, y0, y1 = cols.min() + 1, cols.max(), lins.min() + 1, lins.max()
    if h["a_mao"]:
        a, b, c, d = h["corte"]
        w, t = (x1 - x0) / (c - a), (y1 - y0) / (d - b)
        x0, y0 = x0 - a * w, y0 - b * t
        x1, y1 = x0 + w, y0 + t
    return [int(round(v)) for v in (x0, y0, x1, y1)]
