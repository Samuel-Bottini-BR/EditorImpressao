"""Onde o texto cairia pela conta "onde estava na pagina" das Margens iguais (core.margens_scantailor.margens_suaves_mm, a do programa), ao
lado de onde a primeira linha caiu de verdade. Serve para saber se o lugar errado vem dessa conta. Rodar da raiz da copia do projeto.
Uso: python lugar_pela_conta.py <pasta com o.pdf, e.pdf e quem.csv (do quem_manda_no_tamanho.py)> <largura da folha> <altura da folha> p1 p2 ...
"""
import csv, os, sys
import fitz
sys.path[:0] = [os.getcwd(), os.path.dirname(os.path.abspath(__file__))]
from alto_das_aberturas import primeira
from core.margens_scantailor import margens_suaves_mm
S, W, H = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); o, e = fitz.open(S + "/o.pdf"), fitz.open(S + "/e.pdf")
q = {int(r[0]): [float(v) for v in r[1:]] for r in csv.reader(open(S + "/quem.csv")) if r[0].isdigit()}
for n in map(int, sys.argv[4:]):
    _, w, h, x, y = q[n]; m = margens_suaves_mm((w + 20, h + 10), (W, H), ("original", "original"), (x, y))
    print(n, "altura do corte", h, "centro no scan", y, "| pela conta o corte comeca em", round(5 + m.cima, 1), "| primeira linha no PDF", primeira(o, e, n)[0])
