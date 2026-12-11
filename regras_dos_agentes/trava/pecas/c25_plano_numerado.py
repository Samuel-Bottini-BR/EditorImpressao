"""Peça 25: o Plano da ordem tem os itens numerados ("1.", "2."...), nenhum número repetido, para o commit "Item N do
plano" de cada um (D-996). Pega o E23. Teste: tests/test_trava_c25_plano_numerado.py."""

from __future__ import annotations

from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 25
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def conferir(ctx) -> list[Recusa]:
    """A recusa do Plano sem itens numerados, ou com número repetido."""
    o = ctx.ordem
    if o is None or o.campos["Plano"] is None:
        return []                                         # campo que falta: a peça 5
    itens = o.itens_do_plano()
    if not itens:
        return [Recusa(NUMERO, "o Plano não tem os itens numerados (\"1.\", \"2.\"...)",
                       "o agente guarda um commit \"Item N do plano: ...\" por número (D-996)")]
    repetidos = sorted({n for n in itens if itens.count(n) > 1})
    if repetidos:
        return [Recusa(NUMERO, f"o Plano repete o número {', '.join(map(str, repetidos))}: cada item tem o seu")]
    return []
