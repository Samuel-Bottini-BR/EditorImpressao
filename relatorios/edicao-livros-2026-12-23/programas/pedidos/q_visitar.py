# Passa por todas as páginas do livro na tela, uma vez cada, antes da lista "Antes de processar" (continuação 5, 31/12). Mostrar a
# página acerta os avisos dela; sem isto, a lista crescia uma página por vez (História da cultura I: 4 voltas). Não muda nada.
from core import pipeline as PL
import fitz
p = J.projeto
doc = fitz.open(p.caminho_entrada)
for n, pg in enumerate(p.paginas):
    if pg.apagada:
        continue
    J.tela_conferir.ir_para_pagina(n)
    esperar(0.15)
    PL.renderizar_pagina(doc, p, pg, dpi=50)
doc.close()
esperar(3)
escreva("visitadas", len(p.paginas))
