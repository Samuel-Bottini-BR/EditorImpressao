"""Peça 30: a ordem de quem confere tem, no Guia de leitura, a linha "- **Lista ao redor:** <caminho>", e o arquivo existe
(a lista do comando `testes-afetados`; D-1015, o nome da linha dado pela gerente em 09/12). Pega o E14. Teste:
tests/test_trava_c30_lista_ao_redor.py."""

from __future__ import annotations

from pathlib import Path

from ...porteiro_mudancas import QUEM_CONFERE
from ..comum import caminhos
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import ITEM_ROTULO, linhas, normal
from ..comum.recusa import Recusa

NUMERO = 30
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)
ROTULO = "Lista ao redor"


def lista_ao_redor(o) -> str | None:
    """O caminho escrito na linha "Lista ao redor" do Guia de leitura (sem as crases), ou None."""
    for l in linhas(o.campos.get("Guia de leitura")):
        m = ITEM_ROTULO.match(l.strip())
        if m and normal(m.group(1)) == normal(ROTULO):
            return m.group(2).strip().strip("`").strip()
    return None


def conferir(ctx) -> list[Recusa]:
    """A recusa da ordem de quem confere sem a lista ao redor, ou com a lista que não existe."""
    o = ctx.ordem
    if o is None or normal(o.cabecalho().papel or "") not in QUEM_CONFERE:
        return []
    caminho = lista_ao_redor(o)
    if not caminho:
        return [Recusa(NUMERO, f"a ordem de conferência não tem, no Guia de leitura, a linha \"- **{ROTULO}:** "
                               "<caminho>\"", "rode o comando testes-afetados no ramo conferido e cite o arquivo (D-1015)")]
    limpo, _, problema = caminhos.caminho_da_lista(caminho)
    copia = o.cabecalho().copia
    lugares = [ctx.raiz] + ([Path(copia)] if copia and Path(copia).is_absolute() else [])
    if problema or not any((p / limpo).is_file() for p in lugares):
        return [Recusa(NUMERO, f"a lista ao redor {caminho} não existe na pasta principal nem na cópia"
                       + (f" ({problema})" if problema else ""))]
    return []
