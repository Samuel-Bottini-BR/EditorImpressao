# Põe a "Força do preto" (painel "Filtro da página", só nesta página) nas páginas GUARDA["forca"] = {página: valor}, arrastando a
# régua com o mouse, como o Kaique. 31/12, Dicionário: pedaço borrado do scan em que o Preto e branco quebrava a letra.
from PySide6.QtCore import QPoint
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QSlider, QStyle, QStyleOptionSlider
from ui.tela_conferir import PAINEL_FILTRO
c = J.tela_conferir
certo, errado = [], []
for n, alvo in GUARDA["forca"].items():
    QTest.keyClick(c, Qt.Key_E); esperar(0.2)
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(0.4)
    c.paineis.abrir(PAINEL_FILTRO); esperar(0.5)
    b = c.medidor.barra
    if not b.isVisible():                 # a parte "Ajuste" do painel vem fechada: clica no título dela
        parte = b.parentWidget()
        while not hasattr(parte, "cabeca"):
            parte = parte.parentWidget()
        QTest.mouseClick(parte.cabeca, Qt.LeftButton); esperar(0.6)
    pg = J.projeto.paginas[n - 1]
    if pg.filtro != "preto_e_branco" or not b.isVisible():
        errado.append((n, pg.filtro, b.isVisible())); continue
    for _tentativa in range(3):
        op = QStyleOptionSlider(); b.initStyleOption(op)
        alca = b.style().subControlRect(QStyle.CC_Slider, op, QStyle.SC_SliderHandle, b)
        trilho = b.style().subControlRect(QStyle.CC_Slider, op, QStyle.SC_SliderGroove, b)
        meio = alca.center()
        util = trilho.width() - alca.width()
        x = meio.x() + round((alvo - b.value()) / 100 * util)
        QTest.mousePress(b, Qt.LeftButton, Qt.NoModifier, meio); esperar(0.1)
        for i in range(1, 5):
            QTest.mouseMove(b, QPoint(meio.x() + (x - meio.x()) * i // 4, meio.y())); esperar(0.05)
        if alvo == 100:
            QTest.mouseMove(b, QPoint(b.width() + 5, meio.y())); esperar(0.05)
        QTest.mouseRelease(b, Qt.LeftButton, Qt.NoModifier, QPoint(x, meio.y())); esperar(0.7)
        if abs(pg.forca_preto - alvo) <= 3:
            break
    (certo if abs(pg.forca_preto - alvo) <= 3 else errado).append((n, pg.forca_preto))
escreva("certo:", certo); escreva("NÃO CONFERE:", errado)
