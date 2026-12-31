from PySide6.QtWidgets import QComboBox
m=GUARDA["auto"]
cb=[x for x in m.findChildren(QComboBox) if x.isVisible() and any("livro todo" in x.itemText(i) for i in range(x.count()))][0]
cb.setCurrentIndex(0); esperar(1)
escreva(cb.currentText(), m.estado.frase())
