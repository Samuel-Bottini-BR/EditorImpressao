LIVRO = RAIZ / "saida_teste/livros/LUL-014-Artificium.pdf"
# Responde a janela de arquivo: escreve o caminho da CÓPIA do livro no campo "Nome do arquivo" e clica "Abrir".
import os
from PySide6.QtWidgets import QLineEdit, QPushButton, QDialogButtonBox
m = modal()
escreva("janela aberta:", type(m).__name__, m.windowTitle() if m else None)
foto(m, RAIZ / "saida_teste/piloto/fotos/p02_janela_de_arquivo.png")
campo = [w for w in m.findChildren(QLineEdit) if w.isVisible()]
escreva("campos:", [c.objectName() for c in campo])
alvo = os.environ.get("LIVRO_ALVO") or LIVRO
nome = [c for c in campo if c.objectName() == "fileNameEdit"][0]
nome.setText(str(alvo))
botoes = [b for b in m.findChildren(QPushButton) if b.isVisible() and b.text() in ("Abrir", "&Abrir")]
escreva("botões:", [b.text() for b in m.findChildren(QPushButton) if b.isVisible()])
botoes[0].click()
esperar(2)
escreva("depois:", modal())
