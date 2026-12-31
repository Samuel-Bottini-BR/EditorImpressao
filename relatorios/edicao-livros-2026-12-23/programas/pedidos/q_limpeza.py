# "Limpar a sujeira" (painel "Filtro da página", só nesta página) nas páginas GUARDA["limpar"]: abre a lista e clica em
# GUARDA["limpeza"] (código: st_pouco, st_normal, st_muito), como o Kaique. 31/12, Dicionário: a força no máximo traz pontinhos.
from PySide6.QtTest import QTest
from ui.tela_conferir import PAINEL_FILTRO
c = J.tela_conferir
cb = c.seletor_pontinhos
certo, errado = [], []
for n in GUARDA["limpar"]:
    QTest.keyClick(c, Qt.Key_E); esperar(0.2)
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(0.4)
    c.paineis.abrir(PAINEL_FILTRO); esperar(0.4)
    if not cb.isVisible():               # a parte do painel vem fechada: clica no título dela
        parte = cb.parentWidget()
        while not hasattr(parte, "cabeca"):
            parte = parte.parentWidget()
        QTest.mouseClick(parte.cabeca, Qt.LeftButton); esperar(0.6)
    pg = J.projeto.paginas[n - 1]
    if pg.limpar_pontinhos != GUARDA["limpeza"]:
        cb.showPopup(); esperar(0.3)
        v = cb.view()
        QTest.mouseClick(v.viewport(), Qt.LeftButton, Qt.NoModifier,
                         v.visualRect(cb.model().index(cb.findData(GUARDA["limpeza"]), 0)).center()); esperar(0.7)
    (certo if pg.limpar_pontinhos == GUARDA["limpeza"] else errado).append((n, pg.limpar_pontinhos, pg.forca_preto))
escreva("certo:", certo); escreva("NÃO CONFERE:", errado)
