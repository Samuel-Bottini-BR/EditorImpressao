# Clica em "Rodar o automático..." (a faixa azul de baixo) e fotografa o que abre.
from PySide6.QtWidgets import QPushButton
b = [x for x in achar(QPushButton, "Rodar o automático") if x.isVisible()]
escreva("achei:", [x.text() for x in b])
b[0].click()
esperar(3)
m = modal()
escreva("modal:", type(m).__name__ if m else None)
tops = [w for w in app.topLevelWidgets() if w.isVisible()]
escreva("janelas:", [(type(w).__name__, w.windowTitle()) for w in tops])
foto(J, RAIZ / "saida_teste/piloto/fotos/p07_janela.png")
for w in tops:
    if w is not J:
        foto(w, RAIZ / f"saida_teste/piloto/fotos/p07_{type(w).__name__}.png")
