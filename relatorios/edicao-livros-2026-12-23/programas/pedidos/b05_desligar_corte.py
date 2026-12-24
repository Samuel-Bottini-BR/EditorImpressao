# "Sem corte, só Margens iguais" (o terceiro jeito da ordem): abre o Automático, deixa marcada só a etapa "Cortar as
# bordas" e clica "desligar as marcadas" (tira o corte automático do livro todo, como o Kaique faria). Foto antes.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().startswith("Rodar o automático")]
b[0].click() if b else J.abrir_o_automatico()
esperar(3)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
for etapa in ("dividir", "endireitar", "cortar", "limpar", "gravuras", "margens", "cadernos"):
    item = m.lista.item_da_etapa(etapa)
    quer = etapa == "cortar"
    if (item.checkState() == Qt.Checked) != quer:
        item.setCheckState(Qt.Checked if quer else Qt.Unchecked)
esperar(1)
foto(m, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA['nome']}-desligar-corte.png")
escreva("marcadas:", sorted(m.estado.marcadas), "botão:", m.botao_desligar.text(), m.botao_desligar.isEnabled())
GUARDA["auto"] = m
m.botao_desligar.click()
escreva("clicado: desligar as marcadas")
