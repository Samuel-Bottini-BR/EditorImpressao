# Desfaz o corte à mão das páginas GUARDA["soltar"]: ferramenta Cortar, vai a cada uma e clica "usar o corte do programa" (o
# botão do painel "Só nesta página"). Confere pelo recorte que o programa guarda. Continuação 3 (Práticas de oratória, 26/12).
from PySide6.QtWidgets import QPushButton
from PySide6.QtTest import QTest
c = J.tela_conferir
QTest.keyClick(c, Qt.Key_X); esperar(3)
for n in GUARDA["soltar"]:
    if J.projeto.paginas[n - 1].recorte is None:
        escreva(f"p. {n}: já estava no automático"); continue
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1, lambda: False)
    b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().replace("&", "").strip() == "usar o corte do programa"]
    if len(b) != 1:
        escreva(f"p. {n}: NÃO achei o botão ({len(b)})"); continue
    b[0].click(); esperar(6, lambda: J.projeto.paginas[n - 1].recorte is None)
    r = J.projeto.paginas[n - 1].recorte
    escreva(f"p. {n}: {'SOLTA' if r is None else 'NÃO SOLTOU ' + str(r)}")
