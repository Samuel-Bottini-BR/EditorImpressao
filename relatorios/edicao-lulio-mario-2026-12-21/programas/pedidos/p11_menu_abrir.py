# Menu Arquivo > Abrir... (como o Kaique abre outro livro com um livro já aberto). A janela de arquivo fica esperando.
from PySide6.QtGui import QAction
acoes = [a for a in J.findChildren(QAction) if a.text().replace("&", "").startswith("Abrir")]
escreva("ações:", [a.text() for a in acoes])
acoes[0].trigger()
escreva("voltou do menu")
