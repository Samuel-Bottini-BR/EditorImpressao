"""Peça 27: o campo "Prova que falha antes e passa depois" tem a linha "- **Tipo de prova:** print | teste | texto" (um ou
mais) (D-1005). Pega o E25. Teste: tests/test_trava_c27_tipo_de_prova.py."""

from __future__ import annotations

from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 27
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)
TIPOS = ("print", "teste", "texto")


def conferir(ctx) -> list[Recusa]:
    """A recusa da prova sem o tipo, ou com um tipo que não existe."""
    o = ctx.ordem
    if o is None or o.campos["Prova que falha antes e passa depois"] is None:
        return []                                         # campo que falta: a peça 5
    tipos = o.tipos_de_prova()
    if not tipos:
        return [Recusa(NUMERO, "a prova não diz o tipo", "escreva \"- **Tipo de prova:** print | teste | texto\" (um ou "
                                                          "mais)")]
    outros = [t for t in tipos if t not in TIPOS]
    if outros:
        return [Recusa(NUMERO, f"tipo de prova que não existe: {', '.join(outros)} (vale {', '.join(TIPOS)})")]
    return []
