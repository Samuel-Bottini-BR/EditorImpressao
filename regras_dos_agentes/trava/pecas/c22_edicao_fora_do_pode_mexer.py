"""Peça 22: o agente que edita, pelas ferramentas de editar, um arquivo fora do Pode mexer da sua ordem, ou fora da sua
cópia, é barrado na hora (D-956; só as ferramentas de editar, D-965). Pega o E02. Teste:
tests/test_trava_c22_edicao_fora_do_pode_mexer.py."""

from __future__ import annotations

from pathlib import Path

from ..comum import agentes, caminhos, ordens_que_contam
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 22
MOMENTOS = (eg.ABRIR_AGENTE, eg.EDITAR)


def conferir(ctx) -> list[Recusa]:
    e = ctx.entrada
    if e is None:
        return []
    if ctx.momento == eg.ABRIR_AGENTE:
        if e.papel and agentes.esperando_nascer(ctx.raiz, e.papel):
            return [Recusa(NUMERO, f"outro agente do papel {e.papel} ainda não nasceu",
                           "espere ele nascer: a ligação do agente à ordem não pode ficar em dúvida")]
        return []
    if not e.agent_id:
        return []                                           # a gerente não é conferida aqui
    o = ctx.ordem
    if o is None:
        return [Recusa(NUMERO, "o agente não está ligado a nenhuma ordem (aberto sem a trava, ou por outro agente)")]
    copia = Path(o.cabecalho().copia or "")
    arquivo = Path(e.arquivo)
    if not copia.is_absolute() or not arquivo.resolve().is_relative_to(copia.resolve()):
        return [Recusa(NUMERO, f"o arquivo {e.arquivo} está fora da cópia de trabalho da ordem ({copia})")]
    relativo = arquivo.resolve().relative_to(copia.resolve()).as_posix()
    if not caminhos.coberto(relativo, ordens_que_contam.pode_mexer_com_herdados(ctx.raiz, o, ctx.ligacao())):
        return [Recusa(NUMERO, f"o arquivo {relativo} está fora do Pode mexer da ordem",
                       "o agente acrescentou o que não foi pedido")]
    return []
