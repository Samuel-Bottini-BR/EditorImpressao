# Responde a janela de arquivo com a cópia do livro (GUARDA["livro"], caminho inteiro) e clica "Abrir".
from PySide6.QtWidgets import QLineEdit, QPushButton
m = modal()
escreva("janela:", type(m).__name__, m.windowTitle() if m else None)
nome = [c for c in m.findChildren(QLineEdit) if c.objectName() == "fileNameEdit"][0]
nome.setText(GUARDA["livro"])
[b for b in m.findChildren(QPushButton) if b.isVisible() and b.text().replace("&", "") == "Abrir"][0].click()
esperar(30, lambda: J.projeto is not None and modal() is not None)
esperar(3)
p = J.projeto
escreva("tela:", J.telas.currentIndex(), "livro:", p.caminho_entrada if p else None,
        "folhas:", len(p.folhas) if p else None, "camadas:", p.tem_camadas if p else None)
