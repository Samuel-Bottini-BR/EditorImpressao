# Clica "Rodar o automático..." (a faixa "Livro novo") e mostra o que a janela traz marcado de fábrica, sem mudar nada.
from PySide6.QtWidgets import QPushButton
b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().startswith("Rodar o automático")]
escreva("botão:", [x.text() for x in b])
b[0].click()
esperar(4)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
foto(m, TRAB / "fotos" / f"{GUARDA['nome']}-automatico-de-fabrica.png")
escreva("marcadas:", sorted(m.estado.marcadas))
escreva("frase:", m.estado.frase())
escreva({k: m.estado.opcoes.get(k) for k in ("cortar_pelo_conteudo", "filtro_padrao", "margens_iguais", "dividir_como")})
GUARDA["auto"] = m
