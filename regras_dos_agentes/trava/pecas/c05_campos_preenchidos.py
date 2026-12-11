"""Peça 5: os 16 campos do plano (seção 3) existem, com os nomes de 03/12, e nenhum está vazio (D-931, D-932).
Pega o E30. Teste: tests/test_trava_c05_campos_preenchidos.py."""

from __future__ import annotations

from ... import formulario
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import CAMPOS
from ..comum.recusa import Recusa

NUMERO = 5
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def conferir(ctx) -> list[Recusa]:
    if ctx.ordem is None:
        return []
    recusas = [Recusa(NUMERO, f"a seção \"## {t}\" está repetida (vale uma só)") for t in ctx.ordem.secoes_repetidas]
    for campo in CAMPOS:
        corpo = ctx.ordem.campos[campo]
        if corpo is None:
            recusas.append(Recusa(NUMERO, f"falta o campo \"{campo}\""))
        elif formulario.vazio(corpo):
            recusas.append(Recusa(NUMERO, f"o campo \"{campo}\" está vazio",
                                  "\"Não se aplica: motivo\" vale; \"a preencher\", \"idem\" e afins não"))
    return recusas
