# Na janela "Confirmar e processar", volta sem processar (o botão de cancelar da própria janela).
from PySide6.QtWidgets import QPushButton
m = modal()
bs = [b.text() for b in m.findChildren(QPushButton) if b.isVisible()]
escreva("botões:", bs)
alvo = [b for b in m.findChildren(QPushButton) if b.isVisible() and b.text().replace("&", "").strip().lower() in ("cancelar", "voltar", "fechar")]
if alvo:
    alvo[0].click()
else:
    m.reject()
esperar(3, lambda: modal() is None)
escreva("modal agora:", modal())
