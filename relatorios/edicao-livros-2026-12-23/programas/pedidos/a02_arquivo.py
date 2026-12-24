# Responde a janela de arquivo com a cópia do livro (GUARDA["livro"]) e clica "Abrir".
from PySide6.QtWidgets import QLineEdit, QPushButton
m = modal()
escreva("janela:", type(m).__name__, m.windowTitle() if m else None)
nome = [c for c in m.findChildren(QLineEdit) if c.objectName() == "fileNameEdit"][0]
# continuação de 24/12: com o caminho inteiro no campo, a janela do Qt ficou só com o nome e procurou na pasta do
# usuário ("Não achei o arquivo"); entro na pasta primeiro e escrevo só o nome, como a pessoa faria.
m.setDirectory(str(RAIZ / "saida_edicao3b/livros")); esperar(1)
nome.setText(GUARDA["livro"])
[b for b in m.findChildren(QPushButton) if b.isVisible() and b.text().replace("&", "") == "Abrir"][0].click()
esperar(400, lambda: J.telas.currentIndex() == 2 and J.projeto is not None and modal() is None and str(J.projeto.caminho_entrada).endswith(GUARDA["livro"]))
esperar(3)
p = J.projeto
escreva("tela:", J.telas.currentIndex(), "modal:", modal(), "livro:", p.caminho_entrada,
        "folhas:", len(p.folhas), "páginas:", len(p.paginas), "camadas:", p.tem_camadas)
foto(J, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA['nome']}-aberto.png")
