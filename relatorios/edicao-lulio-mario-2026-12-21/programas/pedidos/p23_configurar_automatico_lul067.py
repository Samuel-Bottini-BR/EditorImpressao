# LUL-067: abre o Automático pela faixa azul ("Rodar o automático...") e deixa marcado:
# Endireitar, Cortar (de sempre), Limpar a folha com "Tirar o fundo", Gravuras e fotos (de fábrica) e Margens iguais
# (10/5/10/5 mm) com o alinhamento "onde estava na página" nos dois sentidos. Dividir e Cadernos desmarcados.
# Cada mudança pelo controle da janela (caixinha da lista, botão de rádio, lista de opções), como um clique.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
c.ir_para_pagina(39); esperar(3)       # a página 40, de texto, para o antes/depois da janela
b = [x for x in achar(QPushButton, "Rodar o automático") if x.isVisible()]
b[0].click(); esperar(3)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
lista = m.lista
quero = {"dividir": False, "endireitar": True, "cortar": True, "limpar": True, "gravuras": True,
         "margens": True, "cadernos": False}
for etapa, sim in quero.items():
    item = lista.item_da_etapa(etapa)
    if (item.checkState() == Qt.Checked) != sim:
        item.setCheckState(Qt.Checked if sim else Qt.Unchecked)
esperar(1)
lista.escolher("limpar"); esperar(1)
op = m.painel_de_opcoes
escreva("filtros na lista:", [k for k, r in op.radios_de_filtro.items() if r.isVisible()])
op.radios_de_filtro["tirar_fundo"].click(); esperar(2)
foto(m, RAIZ / "relatorios/edicao-lulio-mario-2026-12-21/prints/LUL067-02-automatico-limpar.png")
lista.escolher("margens"); esperar(1)
for combo in (op.combo_vertical, op.combo_horizontal):
    i = combo.findText("onde estava na página")
    combo.setCurrentIndex(i)
esperar(3)
foto(m, RAIZ / "relatorios/edicao-lulio-mario-2026-12-21/prints/LUL067-03-automatico-margens.png")
escreva("marcadas:", sorted(m.estado.marcadas))
escreva("opções:", {k: m.estado.opcoes.get(k) for k in ("filtro_padrao", "margens_mm", "margens_alinhamento",
                                                        "respeitar_gravuras_achadas", "endireitar_como")})
escreva("frase:", m.estado.frase())
GUARDA["auto"] = m
