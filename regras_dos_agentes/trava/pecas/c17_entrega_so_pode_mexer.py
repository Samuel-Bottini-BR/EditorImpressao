"""Peça 17: na entrega, tudo o que o ramo da ordem mudou depois da partida está no Pode mexer (o herdado da continuada
também, D-945); é a única que vê o que o agente grava rodando um programa. Pega o E02. Teste:
tests/test_trava_c17_entrega_so_pode_mexer.py."""

from __future__ import annotations

import posixpath

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum import ordens_que_contam, ramo_da_ordem
from ..comum.recusa import Recusa

NUMERO = 17
MOMENTOS = (eg.ENTREGAR,)


def pode_mexer(ctx, o) -> list[str]:
    """O Pode mexer da ordem e, se ela continua outra, o das ordens do mesmo trabalho (o que ela herda)."""
    lista = o.lista("Pode mexer").caminhos
    if o.continua():
        lista = lista + ordens_que_contam.pode_mexer_da_pasta(ctx.raiz, posixpath.dirname(o.caminho), ctx.ligacao())
    return lista


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    cab = o.cabecalho()
    fora = ramo_da_ordem.fora_do_pode_mexer(ctx.raiz, git.commit_completo(ctx.raiz, cab.partida),
                                            git.commit_completo(ctx.raiz, cab.ramo), pode_mexer(ctx, o))
    if fora:
        return [Recusa(NUMERO, f"o ramo mudou arquivo fora do Pode mexer: {', '.join(fora[:5])}",
                       "o agente acrescentou o que não foi pedido")]
    return []
