"""Escreve no fim do ONDE-PAREI a lista "As páginas, uma linha cada", a partir das notas que o revisor anotou (dicionário N de um arquivo .py) e da
medida da letra mais grossa (saída de engrossou.py). Reescreve só essa parte. Uso: python linhas_das_paginas.py <ONDE-PAREI.md> <notas.py> <engrossou.txt>
"""
import re, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import onde, livro
MARCA = "## As páginas, uma linha cada"
md, notas, eng = sys.argv[1:4]; g = {}; exec(open(notas, encoding="utf-8").read(), g); N = g["N"]
G = {int(l.split()[0]) for l in open(eng) if "meio" in l and float(l.split()[6]) >= 1.10}
t = open(md, encoding="utf-8").read(); t = t.split(MARCA)[0].rstrip() + "\n\n" + MARCA + "\n\nCada uma aberta ao lado do original. \"(faixas)\" = erro 4, a letra sai mais grossa em faixas de linhas do que no scan (as outras 89 não têm).\n\n"
t += "\n".join(f"- p. {n} (livro {livro(n)}, folha {onde(n)[0]} {onde(n)[1]}): {N[n]}{' (faixas)' if n in G else ''}" for n in sorted(N)) + "\n"
open(md, "w", encoding="utf-8").write(t); print(len(N), "páginas;", len(G & set(N)), "com faixas")
