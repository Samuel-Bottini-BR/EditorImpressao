# Lista os avisos do "Para revisar" de cada página.
import collections
esperar(10, lambda: False)
p = J.projeto
cont = collections.Counter()
linhas = []
for i, pg in enumerate(p.paginas):
    al = list(getattr(pg, "alertas", None) or []) + list(p.folhas[pg.folha].alertas or [])
    for a in al:
        cont[a] += 1
    if al:
        linhas.append(f"{i + 1}: {al}")
escreva("contagem:", dict(cont))
escreva("\n".join(linhas))
