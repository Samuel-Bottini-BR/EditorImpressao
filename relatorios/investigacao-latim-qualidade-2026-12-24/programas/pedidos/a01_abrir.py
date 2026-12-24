# Abre um livro pela tela inicial (clique na área "Abrir um PDF"), ou pelo menu Arquivo > Abrir se já houver livro.
# A janela de arquivo é respondida pelo pedido a02 (ela segura este pedido até alguém responder).
from PySide6.QtTest import QTest
from PySide6.QtGui import QAction
if J.telas.currentIndex() == 0:
    QTest.mouseClick(J.tela_inicio.area, Qt.LeftButton)
else:
    [a for a in J.findChildren(QAction) if a.text().replace("&", "").startswith("Abrir")][0].trigger()
escreva("voltou do clique")
