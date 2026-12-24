from PySide6.QtWidgets import QComboBox
m=GUARDA["auto"]; c=m.painel_de_opcoes.controles
m.lista.escolher("cortar"); esperar(1)
if c["borda_preta"].isChecked(): c["borda_preta"].click()
esperar(1)
cb=[x for x in m.findChildren(QComboBox) if x.isVisible() and any("livro todo" in x.itemText(i) for i in range(x.count()))][0]
escreva([cb.itemText(i) for i in range(cb.count())])
i=[j for j in range(cb.count()) if "nesta" in cb.itemText(j) or "só esta" in cb.itemText(j)]
if i: cb.setCurrentIndex(i[0])
esperar(1)
escreva("rodar:", cb.currentText(), m.estado.frase(), {k: m.estado.opcoes.get(k) for k in ("borda_preta",)})
foto(m, RAIZ/"saida_edicao3b/piloto/fotos/MFS006-auto-capa.png")
