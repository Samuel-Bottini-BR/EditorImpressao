# Responde "Sim, tirar o fundo" (clique no botão da caixa).
from PySide6.QtWidgets import QAbstractButton
m = J.aviso_do_fundo
[b for b in m.findChildren(QAbstractButton) if b.text() == "Sim, tirar o fundo"][0].click()
esperar(3)
p = J.projeto
escreva("filtro do livro:", p.filtro_padrao, "limpar:", p.limpar, "páginas em tirar o fundo:", sum(1 for x in p.paginas if x.filtro == "tirar_fundo"))
escreva("modal:", modal())
