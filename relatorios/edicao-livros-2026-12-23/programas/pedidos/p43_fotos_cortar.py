# Ferramenta Cortar (tecla X): para cada página de GUARDA["justo"], vai até ela, espera desenhar e grava a imagem que a
# ferramenta mostra (o Visualizador), sem mexer em nada. As imagens servem para calc_justo.py achar onde arrastar as alças.
from PySide6.QtWidgets import QWidget
from PySide6.QtTest import QTest

def desenhou(vis) -> bool:
    """A página já aparece? A tela de "Preparando a prévia..." é toda escura; com a página, parte dela é clara. No livro com
    fundo separado e 400 pontos a prévia passa de 3 s, e a foto saía escura (31/12, Opera parva)."""
    im = vis.grab().toImage().scaled(60, 34)
    claros = sum(im.pixelColor(x, y).lightness() > 110 for x in range(60) for y in range(34))
    return claros > 100


c = J.tela_conferir
QTest.keyClick(c, Qt.Key_E); esperar(1)   # sai da ferramenta antes: a foto e o arrasto têm de achar a tela igual (31/12)
QTest.keyClick(c, Qt.Key_X); esperar(3)
for n in GUARDA["justo"]:
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(3, lambda: False)
    vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
    esperar(60, lambda: desenhou(vis)); esperar(1, lambda: False)
    foto(vis, RASCUNHO / f"justo/tela-p{n:03d}.png")
    escreva(f"p. {n}: recorte {J.projeto.paginas[n - 1].recorte}")
