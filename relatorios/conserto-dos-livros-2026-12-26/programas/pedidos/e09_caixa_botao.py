# Clica, na caixa aberta, no botão com o texto GUARDA["botao"] (ex.: "Rodar nelas também", "Pular esta").
from PySide6.QtWidgets import QPushButton
m = modal()
escreva("caixa:", m.windowTitle() if m else None)
b = [x for x in m.findChildren(QPushButton) if x.text().replace("&", "").strip() == GUARDA["botao"]]
b[0].click()
escreva("clicado:", GUARDA["botao"])
