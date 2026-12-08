"""Peça 18 (furo 1): nenhum commit de junção no ramo do agente depois da partida, sem exceção (D-930). Pega o E20.
Teste: tests/test_trava_c18_entrega_sem_juncao.py."""

from __future__ import annotations

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum import ramo_da_ordem
from ..comum.recusa import Recusa

NUMERO = 18
MOMENTOS = (eg.ENTREGAR,)


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    cab = o.cabecalho()
    j = ramo_da_ordem.juncoes(ctx.raiz, git.commit_completo(ctx.raiz, cab.partida), git.commit_completo(ctx.raiz, cab.ramo))
    if j:
        return [Recusa(NUMERO, f"o ramo tem {len(j)} commit(s) de junção depois da partida ({j[0][:8]})",
                       "agente nunca junta; quem junta é a gerente, antes de abrir")]
    return []
