# Muda de lugar a página GUARDA["mover"] da tira (número a partir de 1) para ANTES da página GUARDA["antes_de"], arrastando a
# miniatura da tira de baixo com o mouse do Qt, como o Kaique (D-615). Se o arrasto do Qt não pegar (a tira tem rolagem),
# usa o mesmo sinal que o soltar da miniatura manda à tela (mover_pedido) e diz isso. Escreve a ordem antes e depois.
# Serve quando o scan traz as folhas fora de ordem (Filosofia e cosmovisão: a folha de rosto é a folha 2).
from PySide6.QtCore import QPoint
from PySide6.QtTest import QTest
c = J.tela_conferir
t = c.tira
de, para = int(GUARDA["mover"]) - 1, int(GUARDA["antes_de"]) - 1
# continuação 5: compara a ordem INTEIRA (olhava só as 8 primeiras; numa página do fim, achava que não moveu e movia de volta)
ordem = lambda: [(p.folha + 1, p.metade) for p in J.projeto.paginas]
perto = lambda o: o[max(0, min(de, para) - 2):max(de, para) + 3]
antes = ordem(); escreva("antes:", perto(antes))
minis = t.miniaturas if hasattr(t, "miniaturas") else t._miniaturas
m, d = minis[de], minis[para]
c.ir_para_pagina(de); esperar(2)
# Pitágoras, 31/12: com o lugar de destino fora da parte da tira que aparece, o arrasto soltava no meio do caminho (na 211, e não na 104)
if abs(de - para) <= 6:
    QTest.mousePress(m, Qt.LeftButton, Qt.NoModifier, m.rect().center()); esperar(0.2)
    alvo = m.mapFromGlobal(d.mapToGlobal(QPoint(2, d.height() // 2)))
    ini = m.rect().center()
    for k in range(1, 11):
        QTest.mouseMove(m, QPoint(ini.x() + (alvo.x() - ini.x()) * k // 10, ini.y() + (alvo.y() - ini.y()) * k // 10)); esperar(0.05)
    QTest.mouseRelease(m, Qt.LeftButton, Qt.NoModifier, alvo); esperar(3)
if ordem() == antes:
    escreva("o arrasto do Qt não pegou; mando o sinal do soltar da miniatura")
    t.mover_pedido.emit(de, para); esperar(3)
escreva("depois:", perto(ordem()))
