"""Peça 3: o pedido diz o modelo e o esforço da ordem; Fable ou "máximo" só com o número da autorização do Samuel no
Cabeçalho, cuja linha no Livro cita esta ordem (D-897). Pega o E02. Teste: tests/test_trava_c03_modelo_e_esforco.py."""

from __future__ import annotations

import re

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
    e, o = ctx.entrada, ctx.ordem
    if e is None or o is None:
        return []
    cab = o.cabecalho()
    modelo, esforco = MODELOS.get(_primeira_palavra(cab.modelo)), ESFORCOS.get(_primeira_palavra(cab.esforco))
    recusas = []
    if modelo is None or esforco is None:
        recusas.append(Recusa(NUMERO, f"a ordem não diz um modelo e um esforço conhecidos ({cab.modelo}; {cab.esforco})"))
    if not e.modelo or not e.esforco:
        recusas.append(Recusa(NUMERO, "o pedido não diz o modelo e o esforço",
                              "nenhum agente herda o modelo da sessão por acidente"))
    elif (e.modelo, e.esforco) != (modelo, esforco):
        recusas.append(Recusa(NUMERO, f"o pedido ({e.modelo}, {e.esforco}) não é o da ordem ({modelo}, {esforco})"))
    if modelo == "fable" or esforco == "max":
        linha = cab.modelo if modelo == "fable" else cab.esforco
        numeros = re.findall(r"D-\d{3,}", linha or "")
        livro = ctx.livro()
        if len(numeros) != 1 or not livro.existe(numeros[0]) or o.caminho not in livro.linhas[numeros[0]]:
            recusas.append(Recusa(NUMERO, "Fable ou máximo sem o número da autorização do Samuel no Cabeçalho, com a "
                                          "linha do Livro citando esta ordem"))
    return recusas
