"""Os cartoes dos filtros com a pagina no Original (a segunda parte da previa, imitada): cada um procura a gravura por conta
propria, contra todos usando a que o primeiro achou. Compara cada cartao ponto por ponto e conta as procuras.

Uso: python gravura_uma_vez.py SAIDA.json PAGINA [PAGINA...]"""
import comum

import json
import sys
from pathlib import Path

import core.detectar_regioes as D
import core.pipeline as P
from core import etapas
from core.motor_da_pagina import Guardados, usando
from core.pdf_io import abrir_pdf


def cartoes(nome: str, aproveitar: bool):
    """{filtro: pagina} e quantas vezes a gravura foi procurada."""
    projeto = comum.projeto_da(nome, "original")
    projeto.cortar_bordas = projeto.endireitar = projeto.limpar = projeto.detectar_regioes = False
    P._GEOMETRIAS.clear()
    pagina, guardados, procuras, achada = projeto.paginas[0], Guardados(0), [], None
    de_verdade, garantir = D.detectar, P.garantir_selecao

    def contando(*a, **k):
        procuras.append(1)
        return de_verdade(*a, **k)

    def com_a_achada(proj, pag, *a, **k):
        nonlocal achada
        if aproveitar and achada is not None:
            pag.guardar_selecao(achada, provisoria=False)
            pag.gravura_feita_com = P._assinatura_da_gravura_da_pagina(proj, pag)
        selecao = garantir(proj, pag, *a, **k)
        achada = selecao
        return selecao
    D.detectar, P.garantir_selecao = contando, com_a_achada
    doc, saidas = abrir_pdf(projeto.caminho_entrada), {}
    try:
        for filtro in comum.FILTROS:
            with usando(guardados):
                saidas[filtro], _ = P.renderizar_com_filtro(doc, projeto, pagina, filtro, dpi=projeto.qualidade_dpi)
    finally:
        doc.close()
        D.detectar, P.garantir_selecao = de_verdade, garantir
    assert not etapas.filtro_a_mao(projeto, pagina) and not pagina.selecao      # a pagina de verdade nao foi marcada
    return saidas, len(procuras)


if __name__ == "__main__":
    fichas = {}
    for nome in sys.argv[2:]:
        hoje, quantas = cartoes(nome, False)
        uma, so = cartoes(nome, True)
        fichas[nome] = {"procuras_cada_um_por_si": quantas, "procuras_aproveitando": so,
                        "cartoes": {f: comum.diferenca(hoje[f], uma[f]) for f in comum.FILTROS}}
        print(nome, fichas[nome], flush=True)
    Path(sys.argv[1]).write_text(json.dumps(fichas, ensure_ascii=False, indent=1), encoding="utf-8")
