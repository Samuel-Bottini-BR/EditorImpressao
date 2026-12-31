# Clica "não dividir esta" na folha GUARDA["folha"] (ferramenta Dividir), como o Kaique; se ela já está inteira, nada faz.
# Serve para a folha que traz uma página só (Filosofia e cosmovisão, folha 2: a folha de rosto).
from PySide6.QtTest import QTest
c = J.tela_conferir
f = int(GUARDA["folha"]) - 1
escreva("dividida antes:", J.projeto.folhas[f].dividir, J.projeto.folhas[f].posicao_corte)
if J.projeto.folhas[f].dividir:
    pag = [i for i, p in enumerate(J.projeto.paginas) if p.folha == f][0]
    c.ir_para_pagina(pag); esperar(3)
    QTest.keyClick(c, Qt.Key_D); esperar(3)
    escreva("botão:", c.botao_nao_dividir.text())
    c.botao_nao_dividir.click(); esperar(3)
    QTest.keyClick(c, Qt.Key_F); esperar(2)
escreva("dividida agora:", J.projeto.folhas[f].dividir, "páginas:", len(J.projeto.paginas))
