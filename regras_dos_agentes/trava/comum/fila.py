"""A fila de uma linha só das ordens de um trabalho, e o "trabalhando": uma regra só, com os casos 1 a 4 da lista enxuta.
Pega o E20 e o E23 (duas ordens no mesmo arquivo partindo do mesmo ponto; um trabalho apagando o outro). Teste:
tests/test_trava_comum_fila.py."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ... import livro as livro_
from . import marcas, ordem_lida, ordens_que_contam


@dataclass
class NaFila:
    """Uma ordem que conta, como a fila a vê. `parada` e `sim` são números inteiros do Livro (caso 3)."""

    caminho: str
    continua: str | None
    aberta: bool                    # tem a marca "Aberta" da trava, com selo (caso 1: só ela entra na fila)
    entregue: bool
    fechada: bool
    parada: int | None              # o número da decisão que parou, só se a parada vale (a 16 diz o porquê)
    sim: int | None                 # o número do "pode" desta ordem
    mudou_depois_do_pode: bool = False   # o texto não é o da marca do "pode" (a 21, lida na fila; M4)


def parada_vale(livro: livro_.Livro, caminho: str, data: str, numero: str) -> str | None:
    """None se a marca "Parada" vale (o Livro tem a decisão, com a mesma data, e a linha cita o caminho da ordem);
    senão o porquê. A mesma regra para a fila e para a peça 16."""
    if not livro.existe(numero):
        return f"a decisão {numero} da parada não está no Livro"
    if livro.colunas(numero)[1] != data:
        return f"a data da parada ({data}) não é a da decisão {numero} no Livro"
    if not livro.cita(numero, caminho):
        return f"a linha da decisão {numero} no Livro não cita esta ordem ({caminho})"
    return None


def da_ordem(o: ordem_lida.Ordem, livro: livro_.Livro) -> NaFila:
    """A ordem lida, do jeito da fila (as marcas sem selo certo já vêm fora, por `marcas.ler`)."""
    v = o.marcas.valores
    parada = None
    if "Parada" in v and parada_vale(livro, o.caminho, *v["Parada"]) is None:
        parada = livro_.numero(v["Parada"][1])
    sims = o.sim()
    mudou = "Pode" in v and v["Pode"][2] != marcas.marca_do_texto(o.corpo)
    return NaFila(o.caminho, o.continua(), "Aberta" in v, "Entregue" in v, "Fechada" in v, parada,
                  livro_.numero(sims[0]) if len(sims) == 1 else None, mudou)


def ler(raiz: Path | str, pasta: str, ligacao: str | None, livro: livro_.Livro) -> list[NaFila]:
    """As ordens que contam da pasta, lidas do arquivo na pasta principal, do jeito da fila. `GitFalhou` sobe."""
    return [da_ordem(ordem_lida.ler(g.texto, g.caminho), livro)
            for g in ordens_que_contam.ordens_da_pasta(raiz, pasta, ligacao)]


def trabalhando(o: NaFila) -> bool:
    """Aberta pela trava, sem "Entregue", não fechada e não parada (a mesma regra para a 14 e a 15)."""
    return o.aberta and not o.entregue and not o.fechada and o.parada is None


def _filhas(fila: list[NaFila], mae: str | None) -> list[NaFila]:
    return [o for o in fila if o.aberta and o.continua == mae]


def _ocupa(fila: list[NaFila], f: NaFila) -> bool:
    """Toda filha ocupa o lugar, menos a parada que ninguém continuou (ela espera a escolha do Samuel, D-938)."""
    return not (f.parada is not None and not _filhas(fila, f.caminho))


def _refeita_por(fila: list[NaFila], p: NaFila) -> NaFila | None:
    """A ordem que refez a parada `p`: outra filha da mesma mãe, com o "sim" de número igual ou maior que a parada."""
    if p.parada is None:
        return None
    return next((o for o in _filhas(fila, p.continua) if o is not p and o.sim is not None and o.sim >= p.parada), None)


def recusa_da_nova(fila: list[NaFila], nova: str, continua: str | None, sim: int | None) -> str | None:
    """None se a ordem `nova` pode entrar na fila; senão o porquê. Regra única da fila (a 14 chama)."""
    fila = [o for o in fila if o.caminho != nova]
    mudada = next((o for o in fila if o.aberta and o.mudou_depois_do_pode), None)
    if mudada:
        return f"a ordem {mudada.caminho} mudou depois do \"pode\": a fila não confia nela"
    ocupada = next((o for o in fila if trabalhando(o)), None)
    if ocupada:
        return f"a ordem {ocupada.caminho} ainda está trabalhando nesta pasta: uma por vez"
    if continua is not None:
        x = next((o for o in fila if o.caminho == continua), None)
        if x is None or not x.aberta:
            return f"a ordem {continua} não está na fila (nunca foi aberta pela trava)"
        passo: NaFila | None = x
        while passo is not None:
            refeita = _refeita_por(fila, passo)
            if refeita:
                return (f"a ordem {passo.caminho} parou e foi refeita pela ordem {refeita.caminho}: continue a última "
                        "da fila")
            passo = next((o for o in fila if o.caminho == passo.continua), None) if passo.continua else None
    ocupantes = [f for f in _filhas(fila, continua) if _ocupa(fila, f)]
    if ocupantes and continua is not None:
        return f"a ordem {continua} já foi continuada pela ordem {ocupantes[0].caminho}: continue a última da fila"
    if ocupantes:
        return (f"esta pasta é do trabalho da ordem {ocupantes[0].caminho}: trabalho novo, pasta nova; a volta e a "
                "conferência dizem que continuam a última da fila")
    for p in _filhas(fila, continua):            # as paradas que ninguém continuou: esta ordem as refaz (caso 2)
        if p.parada is not None and (sim is None or sim < p.parada):
            return (f"registre a parada no Livro antes do \"pode\" desta ordem (a parada de {p.caminho} é a "
                    f"D-{p.parada}, e o \"pode\" desta é {'a D-' + str(sim) if sim else 'nenhum'})")
    return None


def ultima(fila: list[NaFila]) -> NaFila | None:
    """A última da fila: a ordem aberta que nenhuma outra ocupa depois (a que uma ordem nova continuaria)."""
    abertas = [o for o in fila if o.aberta and not _refeita_por(fila, o)]
    return next((o for o in abertas if not [f for f in _filhas(fila, o.caminho) if _ocupa(fila, f)]), None)


def trabalho_fechado(fila: list[NaFila]) -> bool:
    """Todas as ordens abertas da pasta estão fechadas (o trabalho acabou; caso 4)."""
    abertas = [o for o in fila if o.aberta]
    return bool(abertas) and all(o.fechada for o in abertas)
