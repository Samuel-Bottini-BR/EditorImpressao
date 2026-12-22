# Responde a janela de arquivo com a cópia do MFS-029.
from PySide6.QtWidgets import QLineEdit, QPushButton
m = modal()
escreva("janela:", type(m).__name__, m.windowTitle() if m else None)
nome = [c for c in m.findChildren(QLineEdit) if c.objectName() == "fileNameEdit"][0]
nome.setText(str(RAIZ / "saida_teste/livros/MFS-029-Filosofia-Concreta-3.pdf"))
[b for b in m.findChildren(QPushButton) if b.isVisible() and b.text() == "Abrir"][0].click()
esperar(2)
escreva("depois:", modal())
