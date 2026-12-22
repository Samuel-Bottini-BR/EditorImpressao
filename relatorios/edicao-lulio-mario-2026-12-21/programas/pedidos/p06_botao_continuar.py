# Clica no botão "Continuar" da tela do livro.
from PySide6.QtWidgets import QPushButton
b = [x for x in achar(QPushButton, "Continuar") if x.isVisible() and x.text() == "Continuar"]
escreva("botões:", len(b), "tela antes:", J.telas.currentIndex())
b[0].click()
ok = esperar(30, lambda: J.telas.currentIndex() == 2)
esperar(3)
escreva("tela:", J.telas.currentIndex(), "modal:", modal())
foto(J, RAIZ / "saida_teste/piloto/fotos/p06_area.png")
