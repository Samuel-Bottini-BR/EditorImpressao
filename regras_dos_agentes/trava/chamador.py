"""O chamador: roda, pela peça 4, todas as peças da pasta `pecas/` que declaram o momento, e junta as recusas de todas.
Pega o E11 (peça esquecida, que ninguém vê desligada). Teste: tests/test_trava_chamador.py."""

from __future__ import annotations

import importlib
import pkgutil

from . import pecas
from .comum import entrada_do_gancho as eg
from .comum.recusa import Recusa
from .pecas import c04_quebra_barra as c04


def nomes_das_pecas() -> list[str]:
    """Os arquivos de `pecas/`, lidos do disco a cada chamada (nunca uma lista escrita à mão)."""
    return sorted(m.name for m in pkgutil.iter_modules(pecas.__path__))


def _problema_de_forma(peca) -> str | None:
    if not isinstance(getattr(peca, "NUMERO", None), int):
        return "não diz o seu número (NUMERO)"
    momentos = getattr(peca, "MOMENTOS", None)
    if not momentos or not set(momentos) <= set(eg.MOMENTOS):
        return "não diz em que momentos roda (MOMENTOS), ou diz um momento que não existe"
    if not callable(getattr(peca, "conferir", None)):
        return "não tem a função conferir"
    return None


def rodar(ctx) -> list[Recusa]:
    """Todas as recusas do momento `ctx.momento`, de todas as peças (não para na primeira: a gerente vê tudo o que
    falta de uma vez). Peça que não abre, ou fora da forma, é recusa da peça 4."""
    recusas: list[Recusa] = []
    for nome in nomes_das_pecas():
        try:
            peca = importlib.import_module(f"{pecas.__name__}.{nome}")
        except Exception as erro:                                    # noqa: BLE001 — peça que não abre barra
            recusas.append(Recusa(c04.NUMERO, f"a peça {nome} não abre ({type(erro).__name__}: {erro})"))
            continue
        problema = _problema_de_forma(peca)
        if problema:
            recusas.append(Recusa(c04.NUMERO, f"a peça {nome} {problema}"))
        elif ctx.momento in peca.MOMENTOS:
            recusas.extend(c04.rodar(peca, ctx))
    return recusas
