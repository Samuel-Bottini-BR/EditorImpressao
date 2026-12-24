# Ferramenta Cortar (tecla X): para cada página de GUARDA["justo"], vai até ela, espera desenhar e grava a imagem que a
# ferramenta mostra (o Visualizador), sem mexer em nada. As imagens servem para calc_justo.py achar onde arrastar as alças.
from PySide6.QtWidgets import QWidget
from PySide6.QtTest import QTest
c = J.tela_conferir
QTest.keyClick(c, Qt.Key_X); esperar(3)
for n in GUARDA["justo"]:
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(10, lambda: False)
    vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
    foto(vis, RAIZ / f"saida_edicao3b/justo/tela-p{n:03d}.png")
    escreva(f"p. {n}: recorte {J.projeto.paginas[n - 1].recorte}")
