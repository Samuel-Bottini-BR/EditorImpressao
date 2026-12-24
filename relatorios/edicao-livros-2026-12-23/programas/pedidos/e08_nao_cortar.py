from PySide6.QtTest import QTest
from PySide6.QtWidgets import QPushButton
c=J.tela_conferir
c.ir_para_pagina(0); esperar(6)
QTest.keyClick(c, Qt.Key_X); esperar(2)
foto(J, RAIZ/"saida_edicao3b/piloto/fotos/MFS006-capa-antes.png")
b=[x for x in J.findChildren(QPushButton) if x.isVisible() and x.text()=="não cortar esta"]
escreva(len(b)); b[0].click(); esperar(15)
escreva("recorte:", J.projeto.paginas[0].recorte)
foto(J, RAIZ/"saida_edicao3b/piloto/fotos/MFS006-capa-depois.png")
QTest.keyClick(c, Qt.Key_E); esperar(10)
foto(J, RAIZ/"saida_edicao3b/piloto/fotos/MFS006-capa-mao.png")
