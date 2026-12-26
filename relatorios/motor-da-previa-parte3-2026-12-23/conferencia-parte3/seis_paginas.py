"""Item 2: as seis páginas, cada uma num livro só dela, pelo caminho dela no Automático. Uso: seis_paginas.py <pdfs> <saida>"""
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core import automatico as A
from core.filtros import NOMES_AMIGAVEIS
from ui.automatico import _guardiao

pdfs, saida = Path(sys.argv[1]), Path(sys.argv[2])
saida.mkdir(parents=True, exist_ok=True)
E3 = ["Endireitar folhas tortas", "Cortar as bordas", "Limpar a folha"]
G = E3 + ["Gravuras e fotos"]
CAMINHOS = {"palatino_p066": (G, "Preto e branco"), "palatino_p067": (G, "Preto e branco"),
            "siebmacher_p009": (G + ["Margens iguais"], "Mágico pro"), "marial_p007": (E3, "Mágico pro"),
            "escola_p035": (G, "Mágico pro"), "graduale_p221": (G, "Preto e branco")}
etapa_de = {v: k for k, v in A.NOMES.items()}
filtro_de = {v: k for k, v in NOMES_AMIGAVEIS.items()}
linhas = {}
for nome, (etapas, filtro) in CAMINHOS.items():
    querem = {etapa_de[e] for e in etapas}
    j = janela_com(pdfs / f"{nome}.pdf")
    t = j.tela_conferir
    g = j.abrir_o_automatico()
    for e in A.ETAPAS:
        it = g.lista.item_da_etapa(e)
        q = Qt.Checked if e in querem else Qt.Unchecked
        if it.checkState() != q:
            it.setCheckState(q)
    g.radios_de_filtro[filtro_de[filtro]].click()
    j._fechar_a_janela_do_automatico()
    for tarefa in list(_guardiao().tarefas):
        tarefa.wait(600000)
    assert j.rodar_o_automatico(esperar=True, perguntar=False)
    assentar(t, motivo=nome)
    imgs = {"tira": da_tira(t, 0)}
    for caminho, clicar in (("ver-todas", t.miniaturas.botao_ver_todas.click), ("escolher", t.paineis.automatico.botao_escolher.click)):
        clicar()
        assert t.pilha_da_tela.currentWidget() is t.todas
        assentar(t, motivo=caminho)
        imgs[caminho] = da_grade(t, 0)
        t.todas.voltar.emit()
        QCoreApplication.processEvents()
    pdf = pdf_de_verdade(j.projeto, {0}, nome)[0]
    linhas[nome] = {"filtro na página": j.projeto.paginas[0].filtro, "pdf": pdf.shape[:2]}
    fila = []
    for onde, img in imgs.items():
        m, mx, fora, razao, red = comparar(img, pdf)
        linhas[nome][onde] = {"tamanho": img.shape[:2], "media": m, "maior": mx, "fora%": fora, "razao": razao}
        fila.append(img)
    fila.append(red)
    alt = max(f.shape[0] for f in fila)
    fila = [cv2.copyMakeBorder(f, 0, alt - f.shape[0], 0, 12, cv2.BORDER_CONSTANT, value=(200, 120, 40)) for f in fila]
    q = np.hstack(fila)
    cv2.imwrite(str(saida / f"{nome}.png"), cv2.resize(q, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))
    print(nome, json.dumps(linhas[nome], ensure_ascii=False), flush=True)
    fechar(j)
(saida / "numeros.json").write_text(json.dumps(linhas, ensure_ascii=False, indent=1), encoding="utf-8")
