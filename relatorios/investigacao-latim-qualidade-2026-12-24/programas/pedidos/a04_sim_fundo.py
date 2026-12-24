# Responde "Este livro tem fundo separado. Quer tirar o fundo?" com o botão "Sim, tirar o fundo" da própria caixa.
from PySide6.QtWidgets import QPushButton
m = modal()
escreva("caixa:", m.windowTitle() if m else None)
b = [x for x in m.findChildren(QPushButton) if x.text().replace("&", "").startswith("Sim, tirar o fundo")]
b[0].click()
esperar(15, lambda: modal() is not m)
esperar(3)
m2 = modal()
escreva("depois:", type(m2).__name__ if m2 else None, m2.windowTitle() if m2 else "")
