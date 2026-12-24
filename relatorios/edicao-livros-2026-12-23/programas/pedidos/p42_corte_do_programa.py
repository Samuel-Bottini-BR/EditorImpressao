# Na ferramenta Cortar, página GUARDA["ir"]: clica "usar o corte do programa" (o botão do painel "Só nesta página") e
# fotografa a ferramenta, para ver onde o corte automático fica.
from PySide6.QtWidgets import QPushButton, QWidget
c = J.tela_conferir
n = int(GUARDA["ir"])
c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(2)
b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().replace("&", "").strip() == "usar o corte do programa"]
escreva("botão:", len(b), "recorte antes:", J.projeto.paginas[n - 1].recorte)
if b:
    b[0].click(); esperar(10, lambda: False)
escreva("recorte depois:", J.projeto.paginas[n - 1].recorte)
vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
foto(vis, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-programa-p{n:03d}.png")
