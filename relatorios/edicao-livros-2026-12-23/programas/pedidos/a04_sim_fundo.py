# Responde a caixa "Este livro tem fundo separado. Quer tirar o fundo?" com "Sim, tirar o fundo" (21/12: a receita do
# tipo A), clicando no botão da própria caixa.
from PySide6.QtWidgets import QPushButton
m = modal()
escreva("caixa:", m.windowTitle() if m else None)
b = [x for x in m.findChildren(QPushButton) if x.text().replace("&", "").startswith("Sim, tirar o fundo")]
b[0].click()
esperar(5, lambda: modal() is None)
esperar(2)
escreva("modal agora:", modal())
