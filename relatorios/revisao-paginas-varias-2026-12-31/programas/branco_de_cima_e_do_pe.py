"""O branco de cima e do pe nas paginas cheias, no PDF editado e dentro do papel do livro no scan. So le.
O alto e o pe do papel no scan sao onde a sombra preta da dobra comeca e acaba (vale neste xerox: ela e cortada reta).
Uso: python branco_de_cima_e_do_pe.py <pasta com o.pdf e e.pdf>
"""
import os, sys
import fitz
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
K = 100 / 25.4


def tinta(p, clip=None):
    x = p.get_pixmap(dpi=100, alpha=False, colorspace=fitz.csGRAY, clip=clip)
    return np.frombuffer(x.samples, np.uint8).reshape(x.height, x.width) < 128


def bloco(m):
    """mm de branco acima da primeira linha e abaixo da ultima, na faixa do meio."""
    w = np.where(m[:, int(.3 * m.shape[1]):int(.7 * m.shape[1])].mean(1) > .06)[0]
    return (w[0] / K, (len(m) - 1 - w[-1]) / K) if len(w) else (999, 999)


def main(pasta):
    o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf"); r = []
    for n in range(7, len(e) + 1):
        c, b = bloco(tinta(e[n - 1]))
        if c > 45 or b > 32: continue                         # so cheias e com cabecalho
        f, l = onde(n); F = tinta(o[f - 1]); W = F.shape[1]
        s = np.where(F[:, int(W * .42):int(W * .58)].any(1))[0]; co, bo = bloco(tinta(o[f - 1], metade(o[f - 1], l)))
        r.append((c, b, co, bo, s[0] / K, (len(F) - 1 - s[-1]) / K))
    m = np.median(np.array(r), 0)
    print(len(r), "paginas; editado: cima", round(m[0], 1), "pe", round(m[1], 1), "mm; no papel do livro: cima", round(m[2] - m[4], 1), "pe", round(m[3] - m[5], 1), "mm; faixa branca acima do papel", round(m[4], 1))


if __name__ == "__main__":
    main(sys.argv[1])
