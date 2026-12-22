# Clica no cartão do livro (o "continuar"), como o Kaique, e espera a área de trabalho.
from PySide6.QtWidgets import QWidget
from PySide6.QtTest import QTest
ini = J.tela_inicio
cartao = [w for w in ini.findChildren(QWidget) if type(w).__name__ == "CartaoDeProjeto"][0]
QTest.mouseClick(cartao, Qt.LeftButton)
ok = esperar(30, lambda: J.telas.currentIndex() == 2)
esperar(4)
escreva("na área de trabalho:", ok, "modal:", modal())
foto(J, RAIZ / "saida_teste/piloto/fotos/p05_area_de_trabalho.png")
