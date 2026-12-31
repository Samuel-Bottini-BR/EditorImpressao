"""Onde o Dividir pos a linha em cada folha, comparado com a sombra da dobra no scan (a coluna mais preta perto do meio).
Linha longe da sombra = uma pagina ganha os restos da sombra e a outra perde papel do lado de dentro. So le.
Uso: python linha_da_divisao.py <o.pdf> <projeto.json> [mm minimos para listar = 5]
"""
import json, os, sys
import fitz, numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import onde

MM = 25.4 / 100


def sombra(pg):
    """Posicao (mm) e altura (mm) da coluna com mais preto entre 46,5% e 51,5% da largura (fora disso ja e letra); soma 3 colunas vizinhas."""
    x = pg.get_pixmap(dpi=100, colorspace=fitz.csGRAY)
    g = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128
    a, b = int(x.w * .465), int(x.w * .515); c = np.stack([g[:, a - 1:b - 1], g[:, a:b], g[:, a + 1:b + 1]]).any(0).sum(0)
    return (a + int(c.argmax())) * MM, c.max() * MM, x.w * MM


def main(orig, proj, minimo=5.0):
    pag = {}
    for n in range(1, 249): pag.setdefault(onde(n)[0], []).append(n)
    o = fitz.open(orig); fs = json.load(open(proj, encoding="utf-8"))["folhas"]; ds = []
    for i, f in enumerate(fs):
        s, alto, larg = sombra(o[i]); d = f['posicao_corte'] * larg - s; ds.append(d)
        if abs(d) >= minimo:
            print(f"folha {i + 1} (p. {pag.get(i + 1, "tirada")}): linha {d:+.1f} mm da sombra; preto na coluna {alto:.0f} mm; linha em {f['posicao_corte']:.3f}; confianca {f['confianca_corte']}")
    print("mediana %.1f mm" % np.median(ds))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 5.0)
