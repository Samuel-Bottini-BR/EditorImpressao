# Menu Ver > "Filtros em tela cheia" (fica aberta até outro pedido fechar).
from PySide6.QtGui import QAction
a = [x for x in J.findChildren(QAction) if x.text().replace("&", "") == "Filtros em tela cheia"]
escreva("ação:", len(a), a[0].isEnabled() if a else None)
a[0].trigger()
escreva("fechou a tela cheia")
