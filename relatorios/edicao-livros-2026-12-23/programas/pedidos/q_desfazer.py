# Clica Editar > Desfazer GUARDA["vezes"] vezes, como o Kaique, e diz o texto do item a cada vez (o programa escreve nele o que
# vai desfazer) e quantas páginas ficaram fora do filtro do livro. Serve para voltar atrás de um teste (Obres vol. 1, 31/12).
from PySide6.QtGui import QAction
for _ in range(GUARDA.get("vezes", 1)):
    a = [x for x in J.findChildren(QAction) if x.text().replace("&", "").startswith("Desfazer") and "fundo" not in x.text()[:24] and x.isEnabled()]
    escreva([x.text() for x in a])
    if not a:
        break
    a[0].trigger(); esperar(4)
from collections import Counter
escreva(Counter((q.filtro, q.fundo_tirado) for q in J.projeto.paginas if not q.apagada), "caixa:", modal())
