"""Escreve no fim do ONDE-PAREI a lista "As páginas, uma linha cada", a partir das notas que o revisor anotou (dicionário N de um arquivo .py; as listas
ALTA e MENOR dizem quem tem os dois erros). Página sem nota é "certa". Reescreve só essa parte. Uso: python linhas_das_paginas.py <ONDE-PAREI.md> <notas.py>
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import onde, livro
MARCA = "## As páginas, uma linha cada"
md, notas = sys.argv[1:3]; g = {}; exec(open(notas, encoding="utf-8").read(), g); N, ALTA, MENOR = g["N"], g["ALTA"], g["MENOR"]
def linha(n):
    erro = "ERRO: começo de capítulo 1,2 a 1,6 cm mais alto que no livro; " if n in ALTA else "ERRO: em branco, menor que as outras (12,8 x 19,1 cm); " if n in MENOR else ""
    nota = "no livro também é em branco" if n in MENOR else N.get(n, "certa")
    return f"- p. {n} (livro {livro(n)}, folha {onde(n)[0]} {onde(n)[1]}): {erro}{nota}"
t = open(md, encoding="utf-8").read().split(MARCA)[0].rstrip() + "\n\n" + MARCA + "\n\nCada uma aberta ao lado do original.\n\n"
open(md, "w", encoding="utf-8").write(t + "\n".join(linha(n) for n in range(1, 210)) + "\n"); print("209 linhas;", len(ALTA), "altas;", len(MENOR), "menores")
