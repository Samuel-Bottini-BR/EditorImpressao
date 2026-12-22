# LUL-067, segunda rodada do Automático: as mesmas etapas, mas o corte "seguindo o conteúdo (como o ScanTailor)".
from PySide6.QtWidgets import QPushButton, QCheckBox
c = J.tela_conferir
c.ir_para_pagina(32); esperar(3)       # a página 33, a da legenda cortada, para o antes/depois
c_auto = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text().startswith("Rodar o automático")]
if c_auto:
    c_auto[0].click()
else:
    J.abrir_o_automatico()
esperar(3)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
lista = m.lista
for etapa, sim in {"dividir": False, "endireitar": True, "cortar": True, "limpar": True, "gravuras": True,
                   "margens": True, "cadernos": False}.items():
    item = lista.item_da_etapa(etapa)
    if (item.checkState() == Qt.Checked) != sim:
        item.setCheckState(Qt.Checked if sim else Qt.Unchecked)
lista.escolher("cortar"); esperar(1)
op = m.painel_de_opcoes
caixa = op.controles["cortar_pelo_conteudo"]
if not caixa.isChecked():
    caixa.click()
esperar(1)
foto(m, RAIZ / "relatorios/edicao-lulio-mario-2026-12-21/prints/LUL067-06-automatico-corte-conteudo.png")
escreva("opções:", {k: m.estado.opcoes.get(k) for k in ("cortar_pelo_conteudo", "filtro_padrao", "margens_alinhamento")})
escreva("marcadas:", sorted(m.estado.marcadas), "frase:", m.estado.frase())
GUARDA["auto"] = m
GUARDA["prefixo_print"] = "LUL067b"
