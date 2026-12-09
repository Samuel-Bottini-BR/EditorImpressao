"""Peça 32: na entrega, há no ramo da ordem um commit "Item N do plano: ..." para cada número do Plano (D-996). Pega o
E23. Teste: tests/test_trava_c32_commit_por_item.py."""

from __future__ import annotations

import re

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 32
MOMENTOS = (eg.ENTREGAR,)
COMMIT_DO_ITEM = re.compile(r"^Item (\d+) do plano:\s*\S", re.M)


def itens_guardados(ctx, o) -> set[int]:
    """Os números de item com um commit "Item N do plano: ..." no ramo da ordem, da partida até a ponta."""
    cab = o.cabecalho()
    msgs = git.mensagens_dos_commits(ctx.raiz, git.commit_completo(ctx.raiz, cab.partida), ate=cab.ramo)
    return {int(n) for _, m in msgs for n in COMMIT_DO_ITEM.findall(m)}


def conferir(ctx) -> list[Recusa]:
    """A recusa da entrega com item do Plano sem o seu commit "Item N do plano"."""
    o = ctx.ordem
    if o is None:
        return []
    faltam = sorted(set(o.itens_do_plano()) - itens_guardados(ctx, o))
    if faltam:
        return [Recusa(NUMERO, f"falta o commit \"Item N do plano: ...\" dos itens {', '.join(map(str, faltam))}",
                       "um commit por item, ao terminar cada um (D-996)")]
    return []
