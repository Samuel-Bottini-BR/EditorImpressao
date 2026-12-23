# Na janela "Antes de processar", clica "ver" (vai às páginas listadas, como o Kaique), em vez de continuar sem olhar.
from PySide6.QtWidgets import QPushButton
m = modal()
escreva("caixa:", type(m).__name__ if m else None)
b = [x for x in m.findChildren(QPushButton) if x.text().replace("&", "").strip() == "ver"]
b[0].click()
esperar(5, lambda: modal() is None)
escreva("modal agora:", modal(), "página da vez:", J.tela_conferir.indice_pagina + 1)
