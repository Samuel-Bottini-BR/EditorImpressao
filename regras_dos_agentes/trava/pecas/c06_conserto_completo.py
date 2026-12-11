"""Peça 6: conserto tem "A regra do programa" (não junto com "O objetivo") e a lista das cópias; a crítica do plano não é
mais exigida (D-1000: "não vai ter mais conferente de plano"). Pega o E04 e o E30. Teste:
tests/test_trava_c06_conserto_completo.py."""

from __future__ import annotations

from ... import formulario
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 6
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def conferir(ctx) -> list[Recusa]:
    """As recusas da ordem de conserto: os dois títulos juntos, ou sem a lista das cópias."""
    o = ctx.ordem
    if o is None:
        return []
    if o.regra_e_objetivo_juntos:
        return [Recusa(NUMERO, "a ordem tem \"A regra do programa\" e \"O objetivo\": é conserto ou construção? (um só)")]
    if not o.conserto:
        return []
    copias = o.campos["Todas as cópias conhecidas"]
    if formulario.vazio(copias) or formulario.nao_se_aplica(copias or ""):
        return [Recusa(NUMERO, "conserto sem a lista das cópias da regra (os achados da vistoria)",
                       "conserto só no lugar do defeito deixa as outras cópias como estavam")]
    return []
