# Clica na área "Abrir um PDF" da tela inicial (clique do Qt na área), como o Kaique.
from PySide6.QtTest import QTest
QTest.mouseClick(J.tela_inicio.area, Qt.LeftButton)
escreva("clique feito; tela agora:", J.telas.currentIndex())
