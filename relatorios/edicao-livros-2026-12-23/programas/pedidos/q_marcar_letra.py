# Diz ao programa que a página é toda de letra: na página GUARDA["pag_marcar"], ferramenta Retângulo (tecla R), "Marcar como"
# Letra, arrasta de canto a canto; depois, se GUARDA["em_todas"], "usar em todas". Por que existe (Ontologia, 31/12): o "Jeito do
# preto e branco" escolhido no Automático ou no painel só vale em página que tem alguma marcação; sem marcação o programa usa o
# automático (core/filtros.aplicar_filtro_com_selecao, "O algoritmo continua de fora, como estava ... Lista de bugs"). A marcação
# de letra não muda mais nada no Preto e branco. ATENÇÃO: "usar em todas" passa por cima do "Deixar em branco" (que também é uma
# marcação): marque as em branco DEPOIS (rodar.py tirar "" "<páginas>").
from PySide6.QtCore import QPoint
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QPushButton
from core import selecao as S
LETRA = {"letra": S.LETRA, "gravura": S.GRAVURA}[GUARDA.get("tipo_marcar", "letra")]   # a "gravura" é para a letra em cinza (D-1199)
c = J.tela_conferir
n = GUARDA["pag_marcar"]
c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(2)
QTest.keyClick(c, Qt.Key_R); esperar(2)
c._escolher_tipo_de_marcacao(LETRA); esperar(1)
e = c.editor_selecao
escreva("editor visível:", e.isVisible(), e.size().toTuple(), "tipo:", c.paineis.marcar_como.tipo)
w, h = e.width(), e.height()
de, para = QPoint(4, 4), QPoint(w - 5, h - 5)
QTest.mouseMove(e, de); esperar(0.2)
QTest.mousePress(e, Qt.LeftButton, Qt.NoModifier, de); esperar(0.2)
for k in range(1, 9):
    QTest.mouseMove(e, QPoint(de.x() + (para.x() - de.x()) * k // 8, de.y() + (para.y() - de.y()) * k // 8)); esperar(0.05)
QTest.mouseRelease(e, Qt.LeftButton, Qt.NoModifier, para); esperar(2)
pg = J.projeto.paginas[n - 1]
escreva("marcação da página:", [(r.get("tipo"), r.get("origem"), str(r)[:160]) for r in pg.selecao])
foto(J, RASCUNHO / f"piloto/fotos/{GUARDA['nome']}-marcar-letra.png")
if GUARDA.get("em_todas") and pg.selecao:
    bs = [b for b in J.findChildren(QPushButton) if b.isVisible() and b.text() == "usar em todas" and "Copia a marcação" in b.toolTip()]
    escreva("botões:", len(bs)); bs[0].click(); esperar(4)
    escreva("páginas com marcação:", sum(1 for q in J.projeto.paginas if q.selecao), "de", len(J.projeto.paginas), "modal:", modal())
