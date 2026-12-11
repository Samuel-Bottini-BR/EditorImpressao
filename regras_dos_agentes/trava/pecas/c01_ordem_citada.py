"""Peça 1: o pedido cita uma ordem, e só uma: `ORDEM.md` ou `ORDEM-<nome>.md`, com o nome como está no disco, numa pasta de
trabalho de `relatorios/` da pasta principal (D-936). Pega o E02. Teste: tests/test_trava_c01_ordem_citada.py."""

from __future__ import annotations

import os
from pathlib import Path

from ..comum import entrada_do_gancho as eg
from ..comum.ordens_que_contam import NOME_DE_ORDEM
from ..comum.recusa import Recusa

NUMERO = 1
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE, eg.ENTREGAR, eg.FECHAR_OU_PARAR)


def _nome_no_disco(arquivo: Path) -> str | None:
    """O nome como está no disco (no Windows, `ordem.md` abre `ORDEM.md`)."""
    try:
        nomes = os.listdir(arquivo.parent)
    except OSError:
        return None
    iguais = [n for n in nomes if n.casefold() == arquivo.name.casefold()]
    return iguais[0] if len(iguais) == 1 else None


def problema_da_ordem(arquivo: Path, raiz: Path) -> str | None:
    """None se o arquivo é uma ordem; senão o porquê. A regra única de "o que é uma ordem"."""
    if not arquivo.is_file():
        return f"a ordem citada não existe: {arquivo}"
    if arquivo.is_symlink():
        return f"a ordem é um atalho, não um arquivo: {arquivo}"
    nome = _nome_no_disco(arquivo)
    if nome is None or not NOME_DE_ORDEM.match(nome):
        return f"o arquivo {nome or arquivo.name} não é ordem (o nome é ORDEM.md ou ORDEM-<nome>.md)"
    relatorios = (raiz / "relatorios").resolve()
    pasta = arquivo.resolve().parent
    if not pasta.is_relative_to(relatorios) or pasta == relatorios:
        return f"a ordem tem de estar numa pasta de trabalho dentro de relatorios/ da pasta principal ({raiz})"
    return None


def conferir(ctx) -> list[Recusa]:
    citadas = ctx.extra.get("ordens_citadas", [])
    if not citadas:
        return [Recusa(NUMERO, "o pedido não cita a ordem de serviço",
                       "escreva uma linha \"Ordem de serviço: <caminho do ORDEM.md>\"")]
    if len(citadas) > 1:
        return [Recusa(NUMERO, f"o pedido cita {len(citadas)} ordens; é uma só")]
    problema = problema_da_ordem(Path(citadas[0]), ctx.raiz)
    return [Recusa(NUMERO, problema)] if problema else []
