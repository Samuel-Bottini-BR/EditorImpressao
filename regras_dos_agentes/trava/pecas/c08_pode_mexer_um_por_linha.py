"""Peça 8: o Pode mexer tem um caminho por linha, a partir da pasta do projeto (sem disco, sem `..`, sem a pasta inteira,
sem começar por `*`). Pega o E02. Teste: tests/test_trava_c08_pode_mexer_um_por_linha.py."""

from __future__ import annotations

from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 8
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def conferir(ctx) -> list[Recusa]:
    if ctx.ordem is None or ctx.ordem.campos["Pode mexer"] is None:
        return []                                         # campo que falta: a peça 5
    lista = ctx.ordem.lista("Pode mexer")
    recusas = [Recusa(NUMERO, p) for p in lista.problemas]
    if not lista.caminhos and not lista.problemas:
        recusas.append(Recusa(NUMERO, "o Pode mexer não tem nenhum caminho"))
    return recusas
