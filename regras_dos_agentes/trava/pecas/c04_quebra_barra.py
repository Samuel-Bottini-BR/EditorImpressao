"""Peça 4: o que a trava não consegue ler ou conferir não passa; toda peça roda por aqui, e a quebra vira recusa.
Pega o E10 (dar como feito o que não conferiu). Teste: tests/test_trava_c04_quebra_barra.py."""

from __future__ import annotations

from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 4
MOMENTOS = eg.MOMENTOS
rodadas: list[tuple[str, str]] = []     # (momento, nome da peça): o que de fato rodou, para o teste do chamador


def conferir(ctx) -> list[Recusa]:
    """Recusa o que não deu para ler (a entrada do gancho, a ordem, o git) antes das outras peças."""
    return [Recusa(NUMERO, f"não deu para conferir: {e}", "nada passa sem conferir") for e in ctx.erros_de_leitura]


def rodar(peca, ctx) -> list[Recusa]:
    """Roda uma peça. Qualquer quebra (inclusive o git que falha) vira recusa dela; resposta que não é lista de
    recusas também."""
    nome = peca.__name__.rsplit(".", 1)[-1]
    rodadas.append((ctx.momento, nome))
    try:
        saida = peca.conferir(ctx)
    except Exception as erro:                                        # noqa: BLE001 — a quebra vira recusa, de propósito
        return [Recusa(getattr(peca, "NUMERO", NUMERO), f"a conferência quebrou ({type(erro).__name__}: {erro})",
                       "nada passa sem conferir")]
    if not isinstance(saida, list) or not all(isinstance(r, Recusa) for r in saida):
        return [Recusa(NUMERO, f"a peça {nome} respondeu fora da forma (precisa ser uma lista de recusas)")]
    return saida
