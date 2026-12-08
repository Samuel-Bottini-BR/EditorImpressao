"""Peça 2: o papel do agente existe em `.claude/agents/` e é o da ordem; o Workflow, que não diz o papel, é recusado
(D-907). Pega o E22. Teste: tests/test_trava_c02_papel.py."""

from __future__ import annotations

from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import normal
from ..comum.recusa import Recusa

NUMERO = 2
MOMENTOS = (eg.ABRIR_AGENTE,)
PASTA_DOS_PAPEIS = ".claude/agents"


def papeis(raiz) -> list[str]:
    """Os papéis que existem: os arquivos de `.claude/agents/` da pasta principal."""
    pasta = raiz / PASTA_DOS_PAPEIS
    return sorted(p.stem for p in pasta.glob("*.md")) if pasta.is_dir() else []


def conferir(ctx) -> list[Recusa]:
    e = ctx.entrada
    if e is None:
        return []
    if e.ferramenta == "Workflow":
        return [Recusa(NUMERO, "o Workflow não diz o papel de cada agente", "abra cada agente pelo seu papel")]
    if not e.papel:
        return [Recusa(NUMERO, "o pedido não diz o papel do agente (subagent_type)")]
    if e.papel not in papeis(ctx.raiz):
        return [Recusa(NUMERO, f"o papel {e.papel} não existe em {PASTA_DOS_PAPEIS}/")]
    if ctx.ordem is not None:
        da_ordem = ctx.ordem.cabecalho().papel
        if da_ordem and normal(da_ordem) != normal(e.papel):
            return [Recusa(NUMERO, f"o papel do pedido ({e.papel}) não é o da ordem ({da_ordem})")]
    return []
