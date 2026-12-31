"""O pe das paginas em que comeca caderno (de 16 em 16: impressas 17, 33, 49...), no scan (em cima) e no PDF (embaixo), para ver
se havia numero de caderno e se ele saiu. So le. Uso: python pes_dos_cadernos.py <pasta com o.pdf e e.pdf> <saida.png> [primeira=13]
"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import livro
from desenho_dos_prints import Livro, corte, lado, moldura


def main(pasta, saida, primeira=13):
    L = Livro(pasta); ns = list(range(primeira, len(L.e) + 1, 16)); d = 70; linhas = []
    for k in range(0, len(ns), 5):
        g = ns[k:k + 5]
        for q, (y0, y1) in ((L.orig, (180, 216)), (L.ed, (184, 220))):
            linhas.append(lado([moldura(corte(q(n, d), (0, y0, 150, y1), d)) for n in g], [f"p. {n} (livro {livro(n)})" for n in g], 8, 14))
    t = Image.new("RGB", (max(i.width for i in linhas), sum(i.height + 6 for i in linhas)), "white"); y = 0
    for i in linhas: t.paste(i, (0, y)); y += i.height + 6
    t.save(saida)


if __name__ == "__main__": main(sys.argv[1], sys.argv[2], *map(int, sys.argv[3:]))
