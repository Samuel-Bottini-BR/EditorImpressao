m = modal()
if m is not None and type(m).__name__ == "FiltrosEmTelaCheia":
    m.botao_fechar.click()
esperar(1)
escreva("modal agora:", modal())
