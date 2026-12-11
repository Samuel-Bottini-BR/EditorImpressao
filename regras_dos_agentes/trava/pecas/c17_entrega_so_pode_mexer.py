"""Peça 17: na entrega, tudo o que o ramo da ordem mudou depois da partida está no Pode mexer (o herdado da continuada
também, D-945); é a única que vê o que o agente grava rodando um programa. Pega o E02. Teste:
tests/test_trava_c17_entrega_so_pode_mexer.py."""

from __future__ import annotations

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum import ordens_que_contam, ramo_da_ordem
from ..comum.recusa import Recusa

NUMERO = 17
MOMENTOS = (eg.ENTREGAR,)


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    cab = o.cabecalho()
    fora = ramo_da_ordem.fora_do_pode_mexer(ctx.raiz, git.commit_completo(ctx.raiz, cab.partida),
                                            git.commit_completo(ctx.raiz, cab.ramo), ordens_que_contam.pode_mexer_com_herdados(ctx.raiz, o, ctx.ligacao()))
    if fora:
        return [Recusa(NUMERO, f"o ramo mudou arquivo fora do Pode mexer: {', '.join(fora[:5])}",
                       "o agente acrescentou o que não foi pedido")]
    return []
