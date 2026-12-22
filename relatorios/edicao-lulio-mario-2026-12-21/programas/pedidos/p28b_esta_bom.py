# Página 9: depois de olhar (todo o texto está lá), clica "está bom assim" no aviso do fundo tirado.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
c.ir_para_pagina(8); esperar(5)
b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text() == "está bom assim"]
escreva("botões:", len(b)); b[0].click(); esperar(1)
escreva("avisos da p. 9 agora:", J.projeto.paginas[8].alertas, getattr(J.projeto.paginas[8], "alertas_aceitos", None))
