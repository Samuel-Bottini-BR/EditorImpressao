# Volta da área de trabalho para a tela "Seus livros" (menu Arquivo > "Voltar para os livros"); depois o q_voltar abre o
# livro de GUARDA["livro_nome"]. Serve para trocar de livro sem ter acabado de fazer um PDF.
from PySide6.QtGui import QAction
[a for a in J.findChildren(QAction) if a.text().replace("&", "") == "Voltar para os livros"][0].trigger()
esperar(20, lambda: J.telas.currentIndex() == 0)
escreva("tela:", J.telas.currentIndex())
