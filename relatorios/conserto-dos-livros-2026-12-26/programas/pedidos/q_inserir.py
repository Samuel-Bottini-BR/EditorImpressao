# Põe uma página em branco ANTES da página GUARDA["inserir_antes"] (número da tira), pelo menu do botão direito da
# miniatura ("adicionar página em branco antes"), como o Kaique. Serve para a folha de rosto cair do lado da frente quando
# a primeira folha do scan traz conteúdo dos dois lados ("O problema social": a lista da coleção e a folha de rosto).
from PySide6.QtCore import QPoint
from ui import desfazer_nesta_pagina as D
c = J.tela_conferir
n = int(GUARDA["inserir_antes"])
antes = len(J.projeto.paginas)
menu = D.abrir_menu(c, n - 1, c.mapToGlobal(QPoint(100, 100)), da_tira=True)
acao = [a for a in menu.actions() if a.text() == D.ANTES_EM_BRANCO]
escreva("menu:", [a.text() for a in menu.actions() if a.text()])
acao[0].trigger(); menu.close(); esperar(3)
escreva("páginas antes:", antes, "agora:", len(J.projeto.paginas), "a nova:", n, "em branco:", getattr(J.projeto.paginas[n - 1], "em_branco", None))
