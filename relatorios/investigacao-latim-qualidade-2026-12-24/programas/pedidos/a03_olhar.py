# Mostra o estado: tela, caixa aberta (título, texto e botões), print da janela e da caixa.
from PySide6.QtWidgets import QPushButton, QLabel
esperar(2)
m = modal()
escreva("tela:", J.telas.currentIndex(), "modal:", type(m).__name__ if m else None, m.windowTitle() if m else "")
if m is not None:
    escreva("botões:", [b.text() for b in m.findChildren(QPushButton) if b.isVisible()])
    try:
        escreva("texto:", m.text())
    except Exception:
        pass
    foto(m, TRAB / "fotos" / f"{GUARDA.get('nome','x')}-caixa.png")
foto(J, TRAB / "fotos" / f"{GUARDA.get('nome','x')}-janela.png")
