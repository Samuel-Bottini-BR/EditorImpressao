# Mostra a caixa que estiver aberta (foto e a lista da janela "Antes de processar"). Só clica "continuar assim mesmo"
# se GUARDA["continuar"] for True, posto por mim DEPOIS de abrir as páginas listadas (lição de 23/12: o pedido antigo
# continuava sozinho, e duas páginas novas da lista passaram sem eu ver). Depois de usar, GUARDA["continuar"] volta a False.
m = modal()
nome = type(m).__name__ if m else None
escreva("caixa:", nome, m.windowTitle() if m else "")
if m is not None:
    foto(m, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-caixa-{nome}.png")
if nome == "JanelaDosAvisos":
    from PySide6.QtWidgets import QListWidget, QTreeWidget, QTableWidget
    for lst in m.findChildren(QListWidget):
        escreva("lista:", [lst.item(i).text() for i in range(lst.count())])
    if GUARDA.get("continuar"):
        m.botao_continuar.click()
        GUARDA["continuar"] = False
        escreva("clicado: continuar assim mesmo (as páginas da lista já foram abertas)")
    else:
        escreva("NÃO continuei: abra as páginas da lista primeiro")
