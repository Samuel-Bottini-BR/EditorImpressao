"""Peça 19 (furo 2): a partida da ordem continua na história do ramo (um `reset` não apaga a volta anterior). Pega o E20.
Teste: tests/test_trava_c19_entrega_partida_na_historia.py."""

from __future__ import annotations

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum import ramo_da_ordem
from ..comum.recusa import Recusa

NUMERO = 19
MOMENTOS = (eg.ENTREGAR,)


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    cab = o.cabecalho()
    partida = git.commit_completo(ctx.raiz, cab.partida)
    if not ramo_da_ordem.partida_na_historia(ctx.raiz, partida, git.commit_completo(ctx.raiz, cab.ramo)):
        return [Recusa(NUMERO, f"a partida {partida[:8]} saiu da história do ramo {cab.ramo}",
                       "o trabalho de antes pode ter sido apagado")]
    return []
