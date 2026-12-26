# Responde a janela de arquivo com a cópia do livro (GUARDA["livro"]) e clica "Abrir". Só isso: quem espera o livro abrir é
# o a05, DEPOIS que este pedido e o a01 terminam. (Lição de 26/12: este pedido roda por cima do a01, parado na janela de
# arquivo; enquanto ele esperava o livro, a janela não podia fechar e o livro não abria. Os "7 minutos para abrir" de
# 24/12, anotados como suspeita do programa, eram o limite de 400 s deste pedido.)
from PySide6.QtWidgets import QLineEdit, QPushButton
m = modal()
escreva("janela:", type(m).__name__, m.windowTitle() if m else None)
nome = [c for c in m.findChildren(QLineEdit) if c.objectName() == "fileNameEdit"][0]
# continuação de 24/12: com o caminho inteiro no campo, a janela do Qt ficou só com o nome e procurou na pasta do
# usuário ("Não achei o arquivo"); entro na pasta primeiro e escrevo só o nome, como a pessoa faria.
m.setDirectory(str(LIVROS)); esperar(1)
nome.setText(GUARDA["livro"])
[b for b in m.findChildren(QPushButton) if b.isVisible() and b.text().replace("&", "") == "Abrir"][0].click()
escreva("clicado: Abrir")
