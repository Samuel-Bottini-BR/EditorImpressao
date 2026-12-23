# Nas páginas GUARDA["tecla"] = {página: "4"}, aperta a tecla do filtro (como o Kaique) e confere o filtro da página.
from PySide6.QtTest import QTest
c = J.tela_conferir
QTest.keyClick(c, Qt.Key_E); esperar(1)
teclas = {"1": Qt.Key_1, "2": Qt.Key_2, "3": Qt.Key_3, "4": Qt.Key_4}
for n, t in GUARDA["tecla"].items():
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
    QTest.keyClick(c, teclas[t]); esperar(2)
    escreva(f"p. {n}: filtro agora {J.projeto.paginas[n - 1].filtro}")
