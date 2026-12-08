"""Os três furos sobre o ramo de uma ordem, numa função só: arquivo fora do Pode mexer, junção depois da partida, partida
fora da história (D-930). Pega o E02 e o E20. Teste: tests/test_trava_comum_ramo_da_ordem.py."""

from __future__ import annotations

from pathlib import Path

from ... import conversa_com_o_git as git
from . import caminhos


def fora_do_pode_mexer(raiz: Path | str, partida: str, ponta: str, pode_mexer: list[str]) -> list[str]:
    """Os arquivos que o ramo mudou depois da partida e que o Pode mexer não cobre (a 17)."""
    return [a for a in git.mudados_entre(raiz, partida, ponta) if not caminhos.coberto(a, pode_mexer)]


def juncoes(raiz: Path | str, partida: str, ponta: str) -> list[str]:
    """Os commits de junção depois da partida, sem exceção nenhuma (a 18; furo 1)."""
    return git.juncoes_depois(raiz, partida, ponta)


def partida_na_historia(raiz: Path | str, partida: str, ponta: str) -> bool:
    """A partida continua na história do ramo? (a 19; furo 2)."""
    return git.e_ancestral(raiz, partida, ponta)


def problemas(raiz: Path | str, partida: str, ponta: str, pode_mexer: list[str], quem: str = "o ramo") -> list[str]:
    """Os três furos juntos, em palavras (a 14 usa no ramo da continuada; a 17, a 18 e a 19, cada uma o seu). Partida
    fora da história vem primeiro: com ela, as outras duas não têm sentido. `GitFalhou` sobe (quem chama recusa)."""
    if not partida_na_historia(raiz, partida, ponta):
        return [f"{quem} perdeu a partida {partida[:8]} da história (furo 2)"]
    saida = []
    fora = fora_do_pode_mexer(raiz, partida, ponta, pode_mexer)
    if fora:
        saida.append(f"{quem} mudou arquivo fora do Pode mexer: {', '.join(fora[:5])}" + (" e outros" if len(fora) > 5
                                                                                        else ""))
    j = juncoes(raiz, partida, ponta)
    if j:
        saida.append(f"{quem} tem {len(j)} commit(s) de junção depois da partida ({j[0][:8]}); agente nunca junta")
    return saida
