# Lista os avisos ("Para revisar") de cada página e da folha, depois do Automático; print da janela.
import collections
esperar(30, lambda: False)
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
foto(J, RAIZ / "saida_teste/piloto/fotos/p25_depois_auto.png")
