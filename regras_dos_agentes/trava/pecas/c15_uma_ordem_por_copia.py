"""Peça 15 (furo 3): nenhuma outra ordem trabalhando na mesma cópia de trabalho; e o Fable trabalha sozinho (D-891, D-897).
Pega o E20 e o E22. Teste: tests/test_trava_c15_uma_ordem_por_copia.py."""

from __future__ import annotations

from pathlib import Path

from ... import conversa_com_o_git as git
from ..comum import entrada_do_gancho as eg
from ..comum import fila, ordem_lida, ordens_que_contam
from ..comum.recusa import Recusa

NUMERO = 15
MOMENTOS = (eg.ABRIR_AGENTE,)


def _e_fable(o: ordem_lida.Ordem) -> bool:
    return ordem_lida.normal(o.cabecalho().modelo or "").startswith("fable")


def _pasta_da_copia(copia: str | None) -> Path | None:
    """A cópia escrita do jeito único; None se ela não existe mais (ninguém trabalha numa pasta que não existe)."""
    if not copia or not Path(copia).is_dir():
        return None
    return git.pasta_da_copia(copia)


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    minha = _pasta_da_copia(o.cabecalho().copia)
    trabalhando = []
    for pasta in ordens_que_contam.todas_as_pastas_com_ordem(ctx.raiz):
        for g in ordens_que_contam.ordens_da_pasta(ctx.raiz, pasta, ctx.ligacao()):
            if g.caminho == o.caminho:
                continue
            outra = ordem_lida.ler(g.texto, g.caminho)
            if fila.trabalhando(fila.da_ordem(outra, ctx.livro())):
                trabalhando.append(outra)
    recusas = []
    for outra in trabalhando:
        if minha is not None and _pasta_da_copia(outra.cabecalho().copia) == minha:
            recusas.append(Recusa(NUMERO, f"a ordem {outra.caminho} ainda trabalha na mesma cópia de trabalho"))
    if trabalhando and (_e_fable(o) or any(_e_fable(x) for x in trabalhando)):
        recusas.append(Recusa(NUMERO, "o Fable trabalha sozinho: há outra ordem trabalhando",
                              "nunca em paralelo com outro agente"))
    return recusas
