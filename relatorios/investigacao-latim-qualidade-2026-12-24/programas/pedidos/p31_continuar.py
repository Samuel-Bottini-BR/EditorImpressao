# Na janela "Antes de processar", clica "continuar assim mesmo". Os avisos da lista são do endireitar e do corte e não
# mudam com quantos pontos a página é refeita (o assunto desta investigação); está escrito no ONDE-PAREI.
m = modal()
escreva("caixa:", type(m).__name__)
m.botao_continuar.click()
esperar(4)
m2 = modal()
escreva("depois:", type(m2).__name__ if m2 else None, m2.windowTitle() if m2 else "")
