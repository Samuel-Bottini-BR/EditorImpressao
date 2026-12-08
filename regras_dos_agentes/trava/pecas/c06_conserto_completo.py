"""Peça 6: conserto tem "A regra do programa" (não junto com "O objetivo"), a lista das cópias e a crítica do plano.
Pega o E04 e o E30. Teste: tests/test_trava_c06_conserto_completo.py."""

from __future__ import annotations

from ... import formulario
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import ITEM_ROTULO, linhas, normal
from ..comum.recusa import Recusa

NUMERO = 6
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def _critica(plano: str | None) -> str | None:
    for l in linhas(plano):
        m = ITEM_ROTULO.match(l)
        if m and normal(m.group(1)) == "critica do plano":
            return m.group(2)
    return None


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    if o.regra_e_objetivo_juntos:
        return [Recusa(NUMERO, "a ordem tem \"A regra do programa\" e \"O objetivo\": é conserto ou construção? (um só)")]
    if not o.conserto:
        return []
    recusas = []
    copias = o.campos["Todas as cópias conhecidas"]
    if formulario.vazio(copias) or formulario.nao_se_aplica(copias or ""):
        recusas.append(Recusa(NUMERO, "conserto sem a lista das cópias da regra (os achados da vistoria)",
                              "conserto só no lugar do defeito deixa as outras cópias como estavam"))
    critica = _critica(o.campos["Plano"])
    if critica is None or formulario.vazio(critica) or formulario.nao_se_aplica(critica):
        recusas.append(Recusa(NUMERO, "conserto sem a crítica do plano (a linha \"Crítica do plano\" do Plano)"))
    return recusas
