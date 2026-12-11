"""Peça 33: na entrega da ordem que muda arquivo do programa, cada decisão das Decisões é citada, pelo número inteiro, num
teste de prova da ponta do ramo: `tests/test_decisoes*.py`, e nas regras dos agentes também os testes delas (D-1008,
D-1027). Pega o E12. Teste: tests/test_trava_c33_prova_de_cada_decisao.py."""

from __future__ import annotations

import re

from ... import conversa_com_o_git as git
from ...livro import NUMERO as NUMERO_DE_DECISAO
from ..comum import caminhos, programa
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 33
MOMENTOS = (eg.ENTREGAR,)
# Onde mora a prova de uma decisão. Sempre: as provas de decisão do programa. Quando o trabalho é nas regras dos
# agentes (o Pode mexer em `regras_dos_agentes/` ou `ganchos/`), também os testes delas (D-1027, escolha da gerente
# num detalhe técnico: onde o teste fica guardado). A regra fica só aqui.
PROVAS = re.compile(r"^tests/test_decisoes[^/]*\.py$")
PROVAS_DAS_REGRAS = re.compile(r"^tests/(?:test_trava_[^/]*|test_conferencias_[^/]*|test_erros)\.py$")
PASTAS_DAS_REGRAS = ("regras_dos_agentes/", "ganchos/")


def onde_vale_a_prova(pode_mexer: list[str]) -> list[re.Pattern]:
    """Os arquivos de teste em que a prova de uma decisão vale, para este Pode mexer."""
    nas_regras = any(caminhos.forma(c).startswith(PASTAS_DAS_REGRAS) for c in pode_mexer)
    return [PROVAS, PROVAS_DAS_REGRAS] if nas_regras else [PROVAS]


def decisoes_com_prova(ctx, ponta: str, onde: list[re.Pattern]) -> set[str]:
    """Os números de decisão citados nos testes de prova (`onde`) da ponta do ramo (o número inteiro, D-1000 também)."""
    citadas: set[str] = set()
    for caminho in git.arquivos_do_commit(ctx.raiz, ponta, "tests"):
        if any(p.match(caminho) for p in onde):
            citadas |= set(NUMERO_DE_DECISAO.findall(git.conteudo_no_commit(ctx.raiz, ponta, caminho) or ""))
    return citadas


def conferir(ctx) -> list[Recusa]:
    """A recusa da entrega que muda o programa com decisão da ordem sem teste que cite o número dela."""
    o = ctx.ordem
    pode_mexer = o.lista("Pode mexer").caminhos if o is not None else []
    if o is None or not programa.muda_o_programa(pode_mexer):
        return []                                         # trabalho que não muda o programa: não se aplica (D-1008)
    provadas = decisoes_com_prova(ctx, git.commit_completo(ctx.raiz, o.cabecalho().ramo), onde_vale_a_prova(pode_mexer))
    faltam = [d for d in o.decisoes() if d not in provadas]
    if faltam:
        return [Recusa(NUMERO, f"decisões sem teste de prova que cite o número: {', '.join(faltam)}",
                       "cada decisão da ordem tem a sua prova de comportamento (D-1008, D-1027)")]
    return []
