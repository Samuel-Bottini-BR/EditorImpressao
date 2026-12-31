# Leva o filtro da página GUARDA["pag_filtro"] (filtro, força, jeito, luz...) ao livro todo: painel "Filtro da página", "Aplicar em"
# > "todas", como o Kaique. Para as páginas que o Automático pulou por já terem algo feito à mão. Diz como ficou cada jeito.
from collections import Counter
from PySide6.QtWidgets import QPushButton
from ui.tela_conferir import PAINEL_FILTRO
c = J.tela_conferir
n = GUARDA["pag_filtro"]
c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
c.paineis.abrir(PAINEL_FILTRO); esperar(1)
bs = [b for b in c.paineis.filtro_da_pagina.findChildren(QPushButton) if b.isVisible() and b.text() == "todas"]
escreva("botões:", len(bs)); bs[0].click(); esperar(4)
escreva("modal:", modal(), Counter((q.filtro, q.algoritmo_preto_branco, q.forca_preto, q.luz_igualar) for q in J.projeto.paginas if not q.apagada))
escreva("em branco:", [i + 1 for i, q in enumerate(J.projeto.paginas) if getattr(q, "em_branco", False) and not q.apagada])
