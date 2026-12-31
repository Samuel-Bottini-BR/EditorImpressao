# Nas páginas pedidas (GUARDA["original"]), aperta a tecla "1" (Original só nesta página), como o Kaique; foto de cada.
from PySide6.QtTest import QTest
c = J.tela_conferir
QTest.keyClick(c, Qt.Key_E); esperar(1)
for n in GUARDA.get("original", []):
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
    QTest.keyClick(c, Qt.Key_1); esperar(1)
    escreva(f"p. {n}: filtro agora {J.projeto.paginas[n - 1].filtro}")
