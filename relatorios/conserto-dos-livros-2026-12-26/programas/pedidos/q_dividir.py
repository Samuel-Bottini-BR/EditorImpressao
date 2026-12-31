# Muda o lugar onde a folha GUARDA["folha"] é dividida, arrastando a linha azul para GUARDA["posicao"] (0 a 1 da largura),
# como o Kaique: ferramenta Dividir (tecla D), "Duas lado a lado" na barra de baixo, arrastar a linha com o mouse do Qt.
# Grava antes e depois em rascunho/piloto/fotos. Serve quando o Dividir cortou no lugar errado (Noologia, folha 65: a linha
# caiu no meio do título "TEMAS NOOLÓGICOS"). No fim volta para "Uma página" e para o Filtro.
from PySide6.QtCore import QPoint
from PySide6.QtTest import QTest
c = J.tela_conferir
f = int(GUARDA["folha"]) - 1
pag = [i for i, p in enumerate(J.projeto.paginas) if p.folha == f][0]
escreva("vizinhas:", [round(J.projeto.folhas[k].posicao_corte, 3) for k in range(max(0, f - 3), min(len(J.projeto.folhas), f + 4))])
c.ir_para_pagina(pag); esperar(8, lambda: c.indice_pagina == pag); esperar(1)
QTest.keyClick(c, Qt.Key_D); esperar(3)
c.botoes_mostrar["duas" if "duas" in c.botoes_mostrar else list(c.botoes_mostrar)[1]].click(); esperar(4)
vis = [v for v in c.visualizadores.values() if v.isVisible() and v.corte_visivel][0]
nome = GUARDA.get("nome", "x")
foto(J, RASCUNHO / f"piloto/fotos/{nome}-dividir-f{f + 1:03d}-antes.png")
a = vis._area
def pt(x): return QPoint(int(round(a.left() + x * a.width())), a.center().y())
de, para = pt(vis.posicao_corte), pt(float(GUARDA["posicao"]))
QTest.mousePress(vis, Qt.LeftButton, Qt.NoModifier, de); esperar(0.2)
for k in range(1, 9):
    QTest.mouseMove(vis, QPoint(de.x() + (para.x() - de.x()) * k // 8, de.y())); esperar(0.05)
QTest.mouseRelease(vis, Qt.LeftButton, Qt.NoModifier, para); esperar(6)
foto(J, RASCUNHO / f"piloto/fotos/{nome}-dividir-f{f + 1:03d}-depois.png")
escreva("folha", f + 1, "agora:", J.projeto.folhas[f].posicao_corte)
list(c.botoes_mostrar.values())[0].click(); esperar(1)
QTest.keyClick(c, Qt.Key_F); esperar(2)
