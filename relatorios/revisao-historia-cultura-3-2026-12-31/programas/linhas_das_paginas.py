"""Escreve no fim do ONDE-PAREI a lista "As páginas, uma linha cada", a partir das notas que o revisor anotou (dicionário N de um arquivo .py; as listas
ALTA, TORTA e BAIXA dizem quem tem cada erro). Página sem nota é "certa". Reescreve só essa parte. Uso: python linhas_das_paginas.py <ONDE-PAREI.md> <notas.py>
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cortadas_a_mao import BRANCAS
from lado_a_lado import onde, livro
MARCA = "## As páginas, uma linha cada"; TOTAL = 197
md, notas = sys.argv[1:3]; g = {}; exec(open(notas, encoding="utf-8").read(), g); N = g["N"]
ERROS = [(g["ALTA"], "ERRO: começo de capítulo 5 a 8 mm mais alto que no livro; "), (g["TORTA"], "ERRO: saiu torta, 1,4 grau; no scan está reta; "), (g["BAIXA"], "ERRO: 1,2 cm mais baixa que a 96; ")]
def linha(n):
    nota = "em branco; no livro também é em branco" if n in BRANCAS else N.get(n, "certa")
    return f"- p. {n} (livro {livro(n)}, folha {onde(n)[0]} {onde(n)[1]}): {''.join(e for q, e in ERROS if n in q)}{nota}"
t = open(md, encoding="utf-8").read().split(MARCA)[0].rstrip() + "\n\n" + MARCA + "\n\nCada uma aberta ao lado do original.\n\n"
open(md, "w", encoding="utf-8", newline="\n").write(t + "\n".join(linha(n) for n in range(1, TOTAL + 1)) + "\n"); print(TOTAL, "linhas;", [len(q) for q, _ in ERROS])
