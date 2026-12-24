# Vai à página GUARDA["ir"], escolhe a ferramenta Cortar (tecla X, como o Kaique) e fotografa a janela, para eu achar as
# alças do corte na foto antes de arrastar (p39).
from PySide6.QtTest import QTest
c = J.tela_conferir
c.ir_para_pagina(int(GUARDA["ir"]) - 1); esperar(8, lambda: c.indice_pagina == int(GUARDA["ir"]) - 1); esperar(2)
QTest.keyClick(c, Qt.Key_X); esperar(15, lambda: False)
foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-cortar-p{int(GUARDA['ir']):03d}.png")
escreva("página:", c.indice_pagina + 1, "recorte:", J.projeto.paginas[c.indice_pagina].recorte, "janela:", J.width(), J.height())
