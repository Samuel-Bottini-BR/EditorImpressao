"""Peça 24: relatório para o Samuel (`relatorios/.../X.md`, sem ordem e ONDE-PAREI) no Pode mexer vem com o `X.html` e o
`X.pdf` (D-995; a mesma regra da K09 na entrega). Pega o E24. Teste: tests/test_trava_c24_relatorio_em_tres_formatos.py."""

from __future__ import annotations

from ... import porteiro_mudancas
from ..comum import caminhos
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 24
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)


def conferir(ctx) -> list[Recusa]:
    """As recusas de cada relatório do Pode mexer sem o `.html` ou o `.pdf` ao lado."""
    o = ctx.ordem
    if o is None or o.campos["Pode mexer"] is None:
        return []
    itens = [c.removeprefix(caminhos.PREFIXO_NOVO) for c in o.lista("Pode mexer").caminhos]
    recusas = []
    for item in itens:
        if "*" in item or not porteiro_mudancas.e_relatorio_para_o_samuel(item):
            continue
        base = item[:-3]
        faltam = [base + ext for ext in (".html", ".pdf") if not any(caminhos.forma(i) == caminhos.forma(base + ext)
                                                                       for i in itens)]
        if faltam:
            recusas.append(Recusa(NUMERO, f"o relatório {item} está no Pode mexer sem {' e '.join(faltam)}",
                                  "relatório para o Samuel vai em três formatos (relatorio.gravar), um por linha"))
    return recusas
