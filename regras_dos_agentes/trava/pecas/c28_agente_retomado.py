"""Peça 28: o agente retomado (SendMessage) só abre a volta 1, a ordem que continua a conferência do trabalho dele; da volta
2 em diante o agente é outro (D-1001). Ao passar, a trava o liga à ordem nova. Pega o E22. Teste:
tests/test_trava_c28_agente_retomado.py."""

from __future__ import annotations

from ...porteiro_mudancas import QUEM_CONFERE
from ..comum import entrada_do_gancho as eg
from ..comum import ordem_lida
from ..comum.recusa import Recusa

NUMERO = 28
MOMENTOS = (eg.ABRIR_AGENTE,)


def _ler(ctx, caminho: str) -> ordem_lida.Ordem | None:
    """A ordem como está no arquivo da pasta principal (a marca vale na hora, D-964), ou None se ela não existe."""
    arquivo = ctx.raiz / caminho
    return ordem_lida.ler(arquivo.read_bytes().decode("utf-8"), caminho) if arquivo.is_file() else None


def _e_conferencia(o: ordem_lida.Ordem) -> bool:
    """A ordem é de quem confere (papel de `QUEM_CONFERE`)?"""
    return ordem_lida.normal(o.cabecalho().papel or "") in QUEM_CONFERE


def conferencias_na_fila(ctx, o: ordem_lida.Ordem) -> int:
    """Quantas ordens de conferência há na fila, de `o` para trás pelo "Continua a ordem" (volta 1 = uma só)."""
    vistas, n = set(), 0
    while o is not None and o.caminho not in vistas:
        vistas.add(o.caminho)
        n += _e_conferencia(o)
        o = _ler(ctx, o.continua()) if o.continua() else None
    return n


def conferir(ctx) -> list[Recusa]:
    """A recusa do agente retomado fora da volta 1 (sem ligação, sem conferência no meio, ou volta 2 em diante)."""
    e, o = ctx.entrada, ctx.ordem
    if e is None or e.retomado is None or o is None:
        return []
    anterior = ctx.extra.get("ordem_anterior")
    if not e.retomado or anterior is None:
        return [Recusa(NUMERO, f"o agente {e.retomado or '(sem o to)'} não está ligado a nenhuma ordem",
                       "retome pelo número do agente que a trava abriu; senão, abra um agente novo")]
    c = _ler(ctx, o.continua()) if o.continua() else None
    if c is None or not _e_conferencia(c) or c.continua() != anterior.caminho:
        return [Recusa(NUMERO, f"a ordem {o.caminho} não continua a conferência do trabalho do agente retomado "
                               f"({anterior.caminho})", "o mesmo agente só volta na volta 1 (D-1001)")]
    if conferencias_na_fila(ctx, o) > 1:
        return [Recusa(NUMERO, "da volta 2 em diante, o agente tem de ser outro (D-1001)",
                       "abra um agente novo, que parte do ONDE-PAREI e do ramo da ordem anterior")]
    return []
