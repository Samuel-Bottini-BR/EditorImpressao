# Abre a janela do Automático e marca as etapas de GUARDA["etapas"]; o corte "seguindo o conteúdo (como o ScanTailor)"
# ligado ou desligado conforme GUARDA["conteudo"] (de fábrica, ligado; desligado = o corte de sempre);
# Margens iguais com "onde estava na página" nos dois sentidos; filtro do "Limpar a folha" em GUARDA["filtro"].
# Não clica "Rodar" (isso é o b02). Print da janela.
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
c.ir_para_pagina(GUARDA.get("pagina_auto", 1) - 1); esperar(3)
b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().startswith("Rodar o automático")]
b[0].click() if b else J.abrir_o_automatico()
esperar(3)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
lista = m.lista
for etapa, sim in GUARDA["etapas"].items():
    item = lista.item_da_etapa(etapa)
    if (item.checkState() == Qt.Checked) != sim:
        item.setCheckState(Qt.Checked if sim else Qt.Unchecked)
op = m.painel_de_opcoes
if GUARDA["etapas"].get("cortar"):
    lista.escolher("cortar"); esperar(1)
    if op.controles["cortar_pelo_conteudo"].isChecked() != GUARDA.get("conteudo", True):
        op.controles["cortar_pelo_conteudo"].click()
if GUARDA["etapas"].get("margens"):
    lista.escolher("margens"); esperar(1)
    for combo in (op.combo_vertical, op.combo_horizontal):
        combo.setCurrentIndex(combo.findText("onde estava na página"))
if GUARDA["etapas"].get("limpar") and GUARDA.get("filtro"):
    lista.escolher("limpar"); esperar(1)
    op.radios_de_filtro[GUARDA["filtro"]].click(); esperar(1)
esperar(2)
foto(m, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA['nome']}-automatico.png")
escreva("marcadas:", sorted(m.estado.marcadas), "frase:", m.estado.frase())
escreva({k: m.estado.opcoes.get(k) for k in ("cortar_pelo_conteudo", "filtro_padrao", "forca_preto",
                                            "misto_so_as_letras", "limpar_pontinhos", "dividir_como")})
GUARDA["auto"] = m
