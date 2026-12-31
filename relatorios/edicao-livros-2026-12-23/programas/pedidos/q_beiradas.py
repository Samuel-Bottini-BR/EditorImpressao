# Quais páginas saem com sombra ou faixa preta na beirada (o livro inteiro como vai sair, a 60 pontos). Para cada lado, a maior
# parte escura (abaixo de 170) de uma coluna ou linha nos 3 mm de fora. Diz as que passam de 15%. Só olha. É triagem: abrir as fotos.
import fitz
import numpy as np
from core import pipeline as PL
p = J.projeto
doc = fitz.open(p.caminho_entrada)
r = {}
for i, q in enumerate(p.paginas):
    if q.apagada:
        continue
    a = np.asarray(PL.renderizar_pagina(doc, p, q, dpi=60)[0])
    a = (a if a.ndim == 2 else a.min(axis=2)) < 170
    f = 7
    v = [float(x) for x in (a[:, :f].mean(0).max(), a[:f].mean(1).max(), a[:, -f:].mean(0).max(), a[-f:].mean(1).max())]
    if max(v) > .15:
        r[i + 1] = [round(x, 2) for x in v]
    esperar(0.01)
doc.close()
for k, nome in enumerate(("esquerda", "cima", "direita", "baixo")):
    escreva(nome, [n for n in r if r[n][k] > .15])
escreva("ao todo:", len(r))
