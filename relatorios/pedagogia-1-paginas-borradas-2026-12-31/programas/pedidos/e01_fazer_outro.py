from PySide6.QtWidgets import QPushButton
w=J.telas.currentWidget()
[b for b in w.findChildren(QPushButton) if b.isVisible() and b.text()=="fazer outro"][0].click()
esperar(3)
escreva(J.telas.currentIndex())
