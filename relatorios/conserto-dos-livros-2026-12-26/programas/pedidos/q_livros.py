# "Voltar para os livros" (menu Arquivo), como o Kaique: da área de trabalho para os cartões. O programa grava antes.
from PySide6.QtGui import QAction
if J.telas.currentIndex() == 2:
    a = [x for x in J.findChildren(QAction) if x.text().replace("&", "").startswith("Voltar para os livros")]
    escreva("menus:", [x.text() for x in a])
    a[0].trigger()
    esperar(20, lambda: J.telas.currentIndex() == 0)
escreva("tela:", J.telas.currentIndex())
