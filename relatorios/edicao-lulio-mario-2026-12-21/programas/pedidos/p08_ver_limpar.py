# Na janela do Automático, escolhe a etapa "Limpar a folha" (clique na linha) e fotografa as opções.
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico"][0]
GUARDA["auto"] = m
lista = m.lista
lista.escolher("limpar")
esperar(8)
foto(m, RAIZ / "saida_teste/piloto/fotos/p08_limpar.png")
lista.escolher("gravuras"); esperar(2)
foto(m, RAIZ / "saida_teste/piloto/fotos/p08_gravuras.png")
lista.escolher("cortar"); esperar(2)
foto(m, RAIZ / "saida_teste/piloto/fotos/p08_cortar.png")
lista.escolher("dividir"); esperar(2)
foto(m, RAIZ / "saida_teste/piloto/fotos/p08_dividir.png")
lista.escolher("margens"); esperar(2)
foto(m, RAIZ / "saida_teste/piloto/fotos/p08_margens.png")
escreva("ok", [a for a in dir(m) if not a.startswith('_')][:80])
