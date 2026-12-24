# (Copiado da primeira rodada.) Ferramenta Cortar: arrasta, de GUARDA["de"] para GUARDA["para"] (pontos da janela), a alça de cima do corte (o quadradinho verde do meio de cima) para baixo,
# até logo acima do título "ADVERTÊNCIA AO LEITOR", com o mouse do Qt (apertar, mover, soltar) na página grande.
from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QWidget
from PySide6.QtTest import QTest
vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
alvo = vis.viewport() if hasattr(vis, "viewport") else vis
de = alvo.mapFrom(J, QPoint(*GUARDA["de"]))
para = alvo.mapFrom(J, QPoint(*GUARDA["para"]))
escreva("alvo:", type(alvo).__name__, "de", de.toTuple(), "para", para.toTuple())
QTest.mouseMove(alvo, de); esperar(0.3)
QTest.mousePress(alvo, Qt.LeftButton, Qt.NoModifier, de); esperar(0.3)
passos = 12
for k in range(1, passos + 1):
    p = QPoint(de.x() + (para.x() - de.x()) * k // passos, de.y() + (para.y() - de.y()) * k // passos)
    QTest.mouseMove(alvo, p); esperar(0.05)
QTest.mouseRelease(alvo, Qt.LeftButton, Qt.NoModifier, para); esperar(15, lambda: False)
escreva("recorte agora:", J.projeto.paginas[J.tela_conferir.indice_pagina].recorte)
foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get("foto_corte","MFS029-cortar-depois")}.png")
