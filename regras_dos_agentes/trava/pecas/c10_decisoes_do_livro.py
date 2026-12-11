"""Peça 10: as Decisões têm os números e, ao lado, as palavras do Samuel copiadas pelo `montar` da coluna inteira da linha
do Livro (D-923); número fora do Livro, palavras trocadas e linha do Livro cortada são recusados. Pega o E27. Teste:
tests/test_trava_c10_decisoes_do_livro.py."""

from __future__ import annotations

import re

from ...livro import NUMERO as NUMERO_DE_DECISAO
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import linhas
from ..comum.recusa import Recusa

NUMERO = 10
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)
COLUNAS_DO_LIVRO = 9
ITEM = re.compile(rf"^- ({NUMERO_DE_DECISAO.pattern})(?:: (.*))?$")


def palavras(livro, numero: str) -> str | None:
    """As palavras do Samuel da decisão (a coluna 3 da linha), ou None se a linha não existe ou está cortada."""
    col = livro.colunas(numero)
    return col[2] if len(col) == COLUNAS_DO_LIVRO else None


def linha_certa(livro, numero: str) -> str | None:
    """A linha que o `montar` escreve nas Decisões, e a trava compara (uma regra só para os dois)."""
    p = palavras(livro, numero)
    return None if p is None else f"- {numero}: {p}"


def conferir(ctx) -> list[Recusa]:
    if ctx.ordem is None or ctx.ordem.campos["Decisões"] is None:
        return []
    livro = ctx.livro()
    recusas, vistos = [], set()
    for l in linhas(ctx.ordem.campos["Decisões"]):
        m = ITEM.match(l)
        if not m:
            recusas.append(Recusa(NUMERO, f"Decisões: a linha \"{l[:60]}\" não é \"- D-nnn: <palavras>\""))
            continue
        numero = m.group(1)
        if numero in vistos:
            recusas.append(Recusa(NUMERO, f"Decisões: {numero} está repetida"))
        vistos.add(numero)
        if not livro.existe(numero):
            recusas.append(Recusa(NUMERO, f"Decisões: {numero} não está no Livro"))
        elif palavras(livro, numero) is None:
            recusas.append(Recusa(NUMERO, f"Decisões: a linha de {numero} no Livro tem colunas a mais ou a menos"))
        elif m.group(2) is None:
            recusas.append(Recusa(NUMERO, f"Decisões: {numero} sem as palavras do Samuel", "rode o montar"))
        elif l != linha_certa(livro, numero):
            recusas.append(Recusa(NUMERO, f"Decisões: as palavras ao lado de {numero} não são as da linha do Livro",
                                  "rode o montar; ninguém escreve as palavras à mão"))
    return recusas
