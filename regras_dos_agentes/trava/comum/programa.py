"""O que é "arquivo do programa" (D-997): `core/`, `ui/`, `tests/`, `regras_dos_agentes/`, `ganchos/` e os `.py` da raiz.
A lista única (peças 26 e 29, e o comando dos testes afetados). Pega o E05. Teste: tests/test_trava_c26_paginas_de_teste.py."""

from __future__ import annotations

from . import caminhos

PASTAS_DO_PROGRAMA = ("core/", "ui/", "tests/", "regras_dos_agentes/", "ganchos/")


def e_arquivo_do_programa(caminho: str) -> bool:
    """O arquivo (um caminho a partir da pasta do projeto) é do programa?"""
    c = caminhos.forma(caminho)
    return c.startswith(PASTAS_DO_PROGRAMA) or ("/" not in c and c.endswith(".py"))


def muda_o_programa(pode_mexer: list[str]) -> bool:
    """Algum item do Pode mexer pode ser arquivo do programa (a pasta inteira, um padrão, ou o arquivo)?"""
    for item in pode_mexer:
        c = caminhos.forma(item)
        if e_arquivo_do_programa(c) or any(caminhos.em_comum(c, p) for p in PASTAS_DO_PROGRAMA):
            return True
        if "/" not in c.rstrip("/") and "*" in c and caminhos.coberto("x.py", [c]):
            return True                                               # um padrão da raiz que pega .py
    return False
