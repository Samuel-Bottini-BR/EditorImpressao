# MFS-029, segunda rodada: as mesmas etapas e mais "Limpar a folha" em Preto e branco (ajustes de fábrica).
from PySide6.QtWidgets import QPushButton
c = J.tela_conferir
c.ir_para_pagina(18); esperar(2)
J.abrir_o_automatico(); esperar(3)
m = [w for w in app.topLevelWidgets() if type(w).__name__ == "JanelaDoAutomatico" and w.isVisible()][0]
lista = m.lista
for etapa, sim in {"dividir": True, "endireitar": True, "cortar": True, "limpar": True, "gravuras": False,
                   "margens": True, "cadernos": False}.items():
    item = lista.item_da_etapa(etapa)
    if (item.checkState() == Qt.Checked) != sim:
        item.setCheckState(Qt.Checked if sim else Qt.Unchecked)
lista.escolher("limpar"); esperar(1)
op = m.painel_de_opcoes
op.radios_de_filtro["preto_e_branco"].click(); esperar(1)
ok = esperar(240, lambda: m.antes_e_depois._tarefa is None); esperar(2)
foto(m, RAIZ / "relatorios/edicao-lulio-mario-2026-12-21/prints/MFS029-03-automatico-preto-e-branco.png")
escreva("pronto:", ok, "marcadas:", sorted(m.estado.marcadas), "frase:", m.estado.frase())
escreva({k: m.estado.opcoes.get(k) for k in ("filtro_padrao", "forca_preto", "misto_so_as_letras", "limpar_pontinhos", "cortar_pelo_conteudo")})
GUARDA["auto"] = m
GUARDA["prefixo_print"] = "MFS029b"
