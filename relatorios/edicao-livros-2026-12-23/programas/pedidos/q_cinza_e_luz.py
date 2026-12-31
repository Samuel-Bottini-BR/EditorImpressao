# Na página GUARDA["pag_filtro"], painel "Filtro da página": liga as caixinhas "Gravuras em tons de cinza" e "Igualar a luz da
# página", como o Kaique. Com a página toda marcada como gravura (q_marcar_letra.py, tipo_marcar="gravura"), a letra sai em cinza,
# como na foto, e o papel quase branco (D-1199). Só essa página muda; o q_filtro_todas.py leva ao livro.
from PySide6.QtWidgets import QCheckBox
from ui.tela_conferir import PAINEL_FILTRO
c = J.tela_conferir
n = GUARDA["pag_filtro"]
QTest = __import__("PySide6.QtTest", fromlist=["QTest"]).QTest
QTest.keyClick(c, Qt.Key_E); esperar(0.3)
c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
c.paineis.abrir(PAINEL_FILTRO); esperar(1)
todas = c.paineis.filtro_da_pagina.findChildren(QCheckBox)
escreva([(w.text(), w.isVisible(), w.isChecked()) for w in todas])
for t in ("Gravuras em tons de cinza", "Igualar a luz da página"):
    w = [q for q in todas if q.text() == t]
    if w and not w[0].isChecked():
        w[0].click(); esperar(1.2)
pg = J.projeto.paginas[n - 1]
escreva(n, "cinza:", pg.gravuras_em_tons_de_cinza, "luz:", pg.luz_igualar, "marcação:", [(r["tipo"], r["origem"]) for r in pg.selecao], modal())
