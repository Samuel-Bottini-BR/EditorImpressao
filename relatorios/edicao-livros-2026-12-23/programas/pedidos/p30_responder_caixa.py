# Responde a caixa que estiver aberta: "Antes de processar" -> "continuar assim mesmo"; foto antes.
m = modal()
nome = type(m).__name__ if m else None
escreva("caixa:", nome, m.windowTitle() if m else "")
if m is not None:
    foto(m, RAIZ / f"saida_edicao3/piloto/fotos/{GUARDA.get('nome','x')}-caixa-{nome}.png")
if nome == "JanelaDosAvisos":
    m.botao_continuar.click()
    escreva("clicado: continuar assim mesmo")
