from PySide6.QtWidgets import QPushButton
b=[b for b in J.findChildren(QPushButton) if b.isVisible() and b.text()=="Continuar"]
b[0].click()
esperar(30, lambda: J.telas.currentIndex()==2)
esperar(3)
escreva(J.telas.currentIndex())
