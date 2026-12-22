# MFS-029: abre o Automático pela faixa e marca: Dividir (o do ScanTailor), Endireitar, Cortar seguindo o conteúdo,
# Margens iguais (onde estava na página). Limpar a folha, Gravuras e Cadernos desmarcados nesta primeira rodada.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
c.ir_para_pagina(9); esperar(3)
b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().startswith("Rodar o automático")]
b[0].click() if b else J.abrir_o_automatico()
esperar(3)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
lista = m.lista
for etapa, sim in {"dividir": True, "endireitar": True, "cortar": True, "limpar": False, "gravuras": False,
                   "margens": True, "cadernos": False}.items():
    item = lista.item_da_etapa(etapa)
    if (item.checkState() == Qt.Checked) != sim:
        item.setCheckState(Qt.Checked if sim else Qt.Unchecked)
op = m.painel_de_opcoes
lista.escolher("dividir"); esperar(1)
escreva("dividir como:", m.estado.opcoes.get("dividir_como"), "capa aberta:", m.estado.opcoes.get("capa_aberta"))
lista.escolher("cortar"); esperar(1)
if not op.controles["cortar_pelo_conteudo"].isChecked():
    op.controles["cortar_pelo_conteudo"].click()
lista.escolher("margens"); esperar(1)
for combo in (op.combo_vertical, op.combo_horizontal):
    combo.setCurrentIndex(combo.findText("onde estava na página"))
lista.escolher("dividir"); esperar(1)
ok = esperar(180, lambda: m.antes_e_depois._tarefa is None)
esperar(2)
escreva("antes/depois pronto:", ok)
foto(m, RAIZ / "relatorios/edicao-lulio-mario-2026-12-21/prints/MFS029-02-automatico.png")
escreva("marcadas:", sorted(m.estado.marcadas), "frase:", m.estado.frase())
GUARDA["auto"] = m
GUARDA["prefixo_print"] = "MFS029"
