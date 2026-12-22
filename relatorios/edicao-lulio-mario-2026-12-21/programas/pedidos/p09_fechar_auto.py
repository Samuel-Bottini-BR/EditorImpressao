m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico"][0]
m.botao_fechar.click(); esperar(1)
escreva("visível:", m.isVisible())
