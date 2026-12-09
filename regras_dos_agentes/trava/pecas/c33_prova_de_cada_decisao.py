"""Peça 33: na entrega da ordem que muda arquivo do programa, cada decisão do campo Decisões tem pelo menos um teste em
`tests/test_decisoes*.py` (na ponta do ramo) que cita o número dela (D-1008). Pega o E12. Teste:
tests/test_trava_c33_prova_de_cada_decisao.py."""

from __future__ import annotations

import re

from ... import conversa_com_o_git as git
from ...livro import NUMERO as NUMERO_DE_DECISAO
from ..comum import entrada_do_gancho as eg
from ..comum import programa
from ..comum.recusa import Recusa

NUMERO = 33
MOMENTOS = (eg.ENTREGAR,)
PROVAS = re.compile(r"^tests/test_decisoes[^/]*\.py$")


def decisoes_com_prova(ctx, ponta: str) -> set[str]:
    """Os números de decisão citados nos `tests/test_decisoes*.py` da ponta do ramo (o número inteiro, D-1000 também)."""
    citadas: set[str] = set()
    for caminho in git.arquivos_do_commit(ctx.raiz, ponta, "tests"):
        if PROVAS.match(caminho):
            citadas |= set(NUMERO_DE_DECISAO.findall(git.conteudo_no_commit(ctx.raiz, ponta, caminho) or ""))
    return citadas


def conferir(ctx) -> list[Recusa]:
    """A recusa da entrega que muda o programa com decisão da ordem sem teste que cite o número dela."""
    o = ctx.ordem
    if o is None or not programa.muda_o_programa(o.lista("Pode mexer").caminhos):
        return []                                         # trabalho que não muda o programa: não se aplica (D-1008)
    provadas = decisoes_com_prova(ctx, git.commit_completo(ctx.raiz, o.cabecalho().ramo))
    faltam = [d for d in o.decisoes() if d not in provadas]
    if faltam:
        return [Recusa(NUMERO, f"decisões sem teste em tests/test_decisoes*.py que cite o número: {', '.join(faltam)}",
                       "cada decisão da ordem tem a sua prova de comportamento (D-1008)")]
    return []
