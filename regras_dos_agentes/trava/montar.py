"""O `montar`: escreve na ordem, ao lado de cada número das Decisões, as palavras do Samuel da linha do Livro, e a lista
dos erros possíveis que a tabela dá (as mesmas funções que as peças 10 e 11 conferem). Teste: tests/test_trava_montar.py."""

from __future__ import annotations

import re
from pathlib import Path

from . import chamador
from .comum import entrada_do_gancho as eg
from .pecas import c10_decisoes_do_livro as c10
from .pecas import c11_erros_possiveis as c11


def _trocar_campo(texto: str, titulo: str, corpo: str) -> str:
    padrao = re.compile(rf"(^##[ \t]+{re.escape(titulo)}[ \t]*\n)(.*?)(?=^##[ \t]|\Z)", re.M | re.S)
    if not padrao.search(texto):
        raise ValueError(f"a ordem não tem o campo \"{titulo}\"")
    return padrao.sub(lambda m: m.group(1) + corpo.rstrip() + "\n\n", texto, count=1)


def montar(arquivo: Path | str) -> str:
    """Devolve o texto da ordem montado (não grava): Decisões com as palavras e a lista dos erros possíveis."""
    ctx = chamador.contexto_do_comando(eg.PODE, arquivo)
    if ctx.ordem is None:
        raise ValueError("não deu para ler a ordem: " + "; ".join(ctx.erros_de_leitura))
    o, livro = ctx.ordem, ctx.livro()
    linhas = []
    for numero in o.decisoes():
        certa = c10.linha_certa(livro, numero)
        if certa is None:
            raise ValueError(f"{numero} não está no Livro, ou a linha dele está cortada")
        linhas.append(certa)
    cab = o.cabecalho()
    pasta = Path(cab.copia) if cab.copia and Path(cab.copia).is_dir() else ctx.raiz
    erros = c11.linhas_dos_erros(o.lista("Pode mexer").caminhos, cab.tipo or "", pasta)
    texto = Path(arquivo).read_bytes().decode("utf-8").replace("\r\n", "\n")
    texto = _trocar_campo(texto, "Decisões", "\n".join(linhas))
    return _trocar_campo(texto, "Erros possíveis deste serviço", "\n".join(erros))
