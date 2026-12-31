# Leva a marcação da página GUARDA["pag_marcar"] ao livro todo: ferramenta Retângulo (tecla R), painel "Propriedades", "Marcação desta
# página" > "usar em todas". Passa por cima das "em branco": marque-as de novo depois. Diz quantas páginas ficaram com cada tipo.
from collections import Counter
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
n = GUARDA["pag_marcar"]
QTest.keyClick(c, Qt.Key_E); esperar(0.5)
c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(2)
QTest.keyClick(c, Qt.Key_R); esperar(2)
from ui.tela_conferir import PAINEL_PROPRIEDADES
c.paineis.abrir(PAINEL_PROPRIEDADES); esperar(1.5)   # com o painel do filtro aberto o botão não aparece (Pitágoras, 31/12)
bs = [b for b in J.findChildren(QPushButton) if b.isVisible() and b.text() == "usar em todas" and "Copia a marcação" in b.toolTip()]
escreva("botões:", len(bs)); bs[0].click(); esperar(4)
escreva("modal:", modal(), Counter(tuple(sorted({r["tipo"] for r in q.selecao})) for q in J.projeto.paginas if not q.apagada))
escreva("em branco:", [i + 1 for i, q in enumerate(J.projeto.paginas) if getattr(q, "em_branco", False) and not q.apagada])
