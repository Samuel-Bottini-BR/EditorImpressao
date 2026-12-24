# Nas páginas pedidas, aperta a tecla "2" (Preto e branco só nesta página), como o Kaique; foto de cada.
from PySide6.QtTest import QTest
c = J.tela_conferir
QTest.keyClick(c, Qt.Key_E); esperar(1)
for n in GUARDA.get("pb", []):
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
    QTest.keyClick(c, Qt.Key_2); esperar(1)
    escreva(f"p. {n}: filtro agora {J.projeto.paginas[n - 1].filtro}")
for n in GUARDA.get("ver", []):
    c.ir_para_pagina(n - 1)
    esperar(8, lambda: c.indice_pagina == n - 1)
    esperar(15, lambda: False)
    foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-area-p{n:03d}.png")
