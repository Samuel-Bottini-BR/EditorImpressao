# Mostra a caixa aberta: tipo, título, listas (a janela "Antes de processar"), botões, campos. Print.
from PySide6.QtWidgets import QListWidget, QPushButton, QLineEdit
esperar(2)
m = modal()
nome = type(m).__name__ if m else None
escreva("caixa:", nome, m.windowTitle() if m else "")
if m is not None:
    foto(m, TRAB / "fotos" / f"{GUARDA.get('nome','x')}-caixa-{nome}.png")
    for lst in m.findChildren(QListWidget):
        escreva("lista:", [lst.item(i).text() for i in range(lst.count())])
    escreva("botões:", [b.text() for b in m.findChildren(QPushButton) if b.isVisible()])
    escreva("campos:", [(c.objectName(), c.text()) for c in m.findChildren(QLineEdit) if c.isVisible()])
    d = getattr(m, "destino", None)
    if d is not None:
        escreva("destino:", getattr(d, "caminho", None))
