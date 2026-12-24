# O Automático com as escolhas que o agente da edição fez no De laudibus (o pedido dele 212650-777 e o b01_automatico
# dele, 23/12 21h25): etapas Endireitar, Cortar (seguindo o conteúdo, como o ScanTailor), Limpar a folha em "Tirar o
# fundo" e Margens iguais com "onde estava na página" nos dois sentidos; Dividir, Gravuras e Cadernos desligados.
# Abre a janela pelo botão "Rodar o automático...", marca e mostra; não roda (b02).
from PySide6.QtWidgets import QPushButton
ETAPAS = {"dividir": False, "endireitar": True, "cortar": True, "limpar": True, "gravuras": False,
          "margens": True, "cadernos": False}
c = J.tela_conferir
c.ir_para_pagina(39); esperar(3)
b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().startswith("Rodar o automático")]
b[0].click()
esperar(4)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
lista = m.lista
for etapa, sim in ETAPAS.items():
    item = lista.item_da_etapa(etapa)
    if (item.checkState() == Qt.Checked) != sim:
        item.setCheckState(Qt.Checked if sim else Qt.Unchecked)
op = m.painel_de_opcoes
lista.escolher("cortar"); esperar(1)
if not op.controles["cortar_pelo_conteudo"].isChecked():
    op.controles["cortar_pelo_conteudo"].click()
lista.escolher("margens"); esperar(1)
for combo in (op.combo_vertical, op.combo_horizontal):
    combo.setCurrentIndex(combo.findText("onde estava na página"))
lista.escolher("limpar"); esperar(1)
op.radios_de_filtro["tirar_fundo"].click(); esperar(2)
foto(m, TRAB / "fotos" / f"{GUARDA['nome']}-automatico.png")
escreva("marcadas:", sorted(m.estado.marcadas))
escreva("frase:", m.estado.frase())
escreva({k: m.estado.opcoes.get(k) for k in ("cortar_pelo_conteudo", "filtro_padrao", "margens_iguais")})
GUARDA["auto"] = m
