# Responde a janela de pasta: escreve a pasta de saída e clica no botão de aceitar.
from PySide6.QtWidgets import QLineEdit, QPushButton
m = modal()
escreva("janela:", type(m).__name__, m.windowTitle())
nome = [c for c in m.findChildren(QLineEdit) if c.objectName() == "fileNameEdit"][0]
nome.setText(str(RAIZ / "saida_edicao3b" / "pdfs"))
bs = [b for b in m.findChildren(QPushButton) if b.isVisible()]
escreva("botões:", [b.text() for b in bs])
[b for b in bs if b.text() not in ("Cancelar",)][0].click()
esperar(1)
escreva("depois:", type(modal()).__name__ if modal() else None)
