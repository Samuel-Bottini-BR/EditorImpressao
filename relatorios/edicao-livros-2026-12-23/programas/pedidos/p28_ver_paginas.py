# Volta à Mão (tecla E) e fotografa as páginas pedidas na área de trabalho, com o aviso de baixo.
from PySide6.QtTest import QTest
c = J.tela_conferir
QTest.keyClick(c, Qt.Key_E); esperar(1)
escreva("ferramenta:", getattr(c, "ferramenta_atual", None) or getattr(c, "ferramenta", None))
for n in GUARDA.get("ver", []):
    c.ir_para_pagina(n - 1)
    esperar(60, lambda: c.indice_pagina == n - 1 and not c.findChild(type(c), "x"))
    esperar(12, lambda: False)
    foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-area-p{n:03d}.png")
    al = J.projeto.paginas[n - 1].alertas
    escreva(f"p. {n}: avisos {al}")
