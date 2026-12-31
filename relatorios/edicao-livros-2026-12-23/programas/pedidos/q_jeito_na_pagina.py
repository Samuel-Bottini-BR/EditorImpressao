# Na página GUARDA["pag_filtro"], painel "Filtro da página": escolhe o "Jeito do preto e branco" (GUARDA["jeito_pb"], o código) na
# lista, como o Kaique. Depois o q_por_forca.py põe a força nela e o q_filtro_todas.py leva ao livro todo. Só essa página muda.
from PySide6.QtWidgets import QComboBox
from ui.tela_conferir import PAINEL_FILTRO
c = J.tela_conferir
n = GUARDA["pag_filtro"]
c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
c.paineis.abrir(PAINEL_FILTRO); esperar(1)
cs = [b for b in c.paineis.filtro_da_pagina.findChildren(QComboBox) if b.findData(GUARDA["jeito_pb"]) >= 0]
escreva("listas:", len(cs), [b.isVisible() for b in cs])
cs[0].setCurrentIndex(cs[0].findData(GUARDA["jeito_pb"])); cs[0].activated.emit(cs[0].currentIndex()); esperar(2)
pg = J.projeto.paginas[n - 1]
escreva(n, pg.filtro, pg.algoritmo_preto_branco, pg.forca_preto, modal())
