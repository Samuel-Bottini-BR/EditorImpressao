"""Peça 11: os erros possíveis são os que a tabela dá para este Pode mexer e este tipo (o `montar` escreve); o tipo é um
dos da tabela, sem "conferência", e o mesmo da ordem continuada (D-937). Pega o E05. Teste:
tests/test_trava_c11_erros_possiveis.py."""

from __future__ import annotations

from pathlib import Path

from ... import conversa_com_o_git as git
from ... import erros
from ..comum import entrada_do_gancho as eg
from ..comum import ordem_lida
from ..comum.ordens_que_contam import RAMO_UNICO
from ..comum.recusa import Recusa

NUMERO = 11
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)
SEM_ERROS = "- Nenhum erro da tabela para este Pode mexer e este tipo de serviço."


def linhas_dos_erros(pode_mexer: list[str], tipo: str, pasta: Path) -> list[str]:
    """As linhas que o `montar` escreve e a trava refaz (uma regra só). `erros.Recusado` sobe."""
    lista, _ = erros.erros_possiveis(pode_mexer, tipo, pasta)
    return [f"- {e['codigo']}: {e['nome']}" for e in lista] or [SEM_ERROS]


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None or o.campos["Erros possíveis deste serviço"] is None:
        return []
    cab, pode = o.cabecalho(), o.lista("Pode mexer")
    if cab.tipo is None or pode.problemas or not pode.caminhos:
        return [Recusa(NUMERO, "não dá para conferir os erros sem o Tipo de serviço e o Pode mexer certos")]
    continua = o.continua()
    if continua:
        texto = git.conteudo_no_commit(ctx.raiz, RAMO_UNICO, continua)
        tipo_dela = ordem_lida.ler(texto, continua).cabecalho().tipo if texto else None
        if tipo_dela and ordem_lida.normal(tipo_dela) != ordem_lida.normal(cab.tipo):
            return [Recusa(NUMERO, f"o tipo ({cab.tipo}) não é o da ordem continuada ({tipo_dela})")]
    pasta = Path(cab.copia) if cab.copia and Path(cab.copia).is_dir() else ctx.raiz
    try:
        certas = linhas_dos_erros(pode.caminhos, cab.tipo, pasta)
    except erros.Recusado as e:
        return [Recusa(NUMERO, f"a tabela de erros recusou: {e}")]
    if ordem_lida.linhas(o.campos["Erros possíveis deste serviço"]) != certas:
        return [Recusa(NUMERO, "a lista dos erros não é a que a tabela dá para este Pode mexer e este tipo",
                       "rode o montar; ninguém escreve a lista à mão")]
    return []
