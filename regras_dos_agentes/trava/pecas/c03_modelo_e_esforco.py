"""Peça 3: o pedido diz o modelo e o esforço da ordem; a ordem de conferência é de esforço alto (D-1000); Fable ou "máximo"
só com a autorização do Samuel no Cabeçalho, cuja linha no Livro cita esta ordem (D-897). Pega o E02. Teste:
tests/test_trava_c03_modelo_e_esforco.py."""

from __future__ import annotations

import re

from ...livro import NUMERO as NUMERO_DE_DECISAO
from ...porteiro_mudancas import QUEM_CONFERE
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import normal
from ..comum.recusa import Recusa

NUMERO = 3
MOMENTOS = (eg.ABRIR_AGENTE,)
MODELOS = {"opus": "opus", "sonnet": "sonnet", "haiku": "haiku", "fable": "fable"}
ESFORCOS = {"baixo": "low", "medio": "medium", "alto": "high", "xhigh": "xhigh", "maximo": "max"}


def _primeira_palavra(valor: str | None) -> str:
    return normal(valor or "").split(" ")[0] if valor else ""


def conferir(ctx) -> list[Recusa]:
    """As recusas do modelo e do esforço do pedido (ou do agente retomado) contra os da ordem."""
    e, o = ctx.entrada, ctx.ordem
    if e is None or o is None:
        return []
    cab = o.cabecalho()
    modelo, esforco = MODELOS.get(_primeira_palavra(cab.modelo)), ESFORCOS.get(_primeira_palavra(cab.esforco))
    recusas = []
    if modelo is None or esforco is None:
        recusas.append(Recusa(NUMERO, f"a ordem não diz um modelo e um esforço conhecidos ({cab.modelo}; {cab.esforco})"))
    elif normal(cab.papel or "") in QUEM_CONFERE and esforco != ESFORCOS["alto"]:
        recusas.append(Recusa(NUMERO, f"a ordem de conferência é de esforço alto, e esta diz {cab.esforco} (D-1000)"))
    if e.retomado is not None:                     # o agente retomado tem o modelo e o esforço da ordem anterior (D-1001)
        anterior = ctx.extra.get("ordem_anterior")
        if anterior is None:
            return recusas                                            # agente sem ligação: a peça 28 recusa
        a = anterior.cabecalho()
        pedido = (MODELOS.get(_primeira_palavra(a.modelo)), ESFORCOS.get(_primeira_palavra(a.esforco)))
        if pedido != (modelo, esforco):
            recusas.append(Recusa(NUMERO, f"o agente retomado trabalha com {a.modelo}, {a.esforco}, e esta ordem pede "
                                          f"{cab.modelo}, {cab.esforco}", "retomado, o agente não muda de modelo"))
    elif not e.modelo or not e.esforco:
        recusas.append(Recusa(NUMERO, "o pedido não diz o modelo e o esforço",
                              "nenhum agente herda o modelo da sessão por acidente"))
    elif (e.modelo, e.esforco) != (modelo, esforco):
        recusas.append(Recusa(NUMERO, f"o pedido ({e.modelo}, {e.esforco}) não é o da ordem ({modelo}, {esforco})"))
    if modelo == "fable" or esforco == "max":
        linha = cab.modelo if modelo == "fable" else cab.esforco
        numeros = NUMERO_DE_DECISAO.findall(linha or "")
        livro = ctx.livro()
        if len(numeros) != 1 or not livro.cita(numeros[0], o.caminho):
            recusas.append(Recusa(NUMERO, "Fable ou máximo sem o número da autorização do Samuel no Cabeçalho, com a "
                                          "linha do Livro citando esta ordem"))
    return recusas
