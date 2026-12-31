"""A altura do cabecalho nas duas paginas de frente (par e impar), no PDF editado e no scan. So le.
A altura e a da primeira linha de texto na faixa do meio da pagina (30% a 70% da largura): uma pinta solta nao conta.
Uso: python altura_dos_pares.py <pasta com o.pdf e e.pdf> [mm minimos para listar]
"""
import os, sys
import fitz
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
K = 100 / 25.4


def alto(p, clip=None):
    x = p.get_pixmap(dpi=100, alpha=False, colorspace=fitz.csGRAY, clip=clip)
    m = np.frombuffer(x.samples, np.uint8).reshape(x.height, x.width) < 128
    w = np.where(m[:, int(.3 * x.width):int(.7 * x.width)].mean(1) > .06)[0]
    return w[0] / K if len(w) else None


def main(pasta, minimo=3.0):
    o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf"); n = 0; dif = []
    for p in range(2, len(e), 2):
        r = []
        for q in (p, p + 1):
            f, l = onde(q); r += [alto(e[q - 1]), alto(o[f - 1], metade(o[f - 1], l))]
        if None in r or r[0] > 45 or r[2] > 45: continue      # so pares em que as duas tem cabecalho
        n += 1; ed, sc = r[2] - r[0], r[3] - r[1]; dif.append(abs(ed - sc))
        if abs(ed) >= minimo: print(f"p. {p} e {p+1}: editado {ed:+.1f} mm, scan {sc:+.1f} mm")
    print(n, "pares com cabecalho nas duas; a edicao mudou no maximo", round(max(dif), 1), "mm; mediana", round(float(np.median(dif)), 1))


if __name__ == "__main__":
    main(sys.argv[1], *(float(v) for v in sys.argv[2:3]))
