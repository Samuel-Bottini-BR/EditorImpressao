"""O que o chamador lê uma vez e entrega a todas as peças: o momento, a entrada do gancho, a ordem, o Livro e a ligação.
Pega o E05 (cada peça lendo do seu jeito). Teste: tests/test_trava_chamador.py."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from ... import conversa_com_o_git as git
from ... import livro as livro_
from . import ordens_que_contam
from .entrada_do_gancho import Entrada
from .ordem_lida import Ordem


@dataclass
class Contexto:
    """O pedido em conferência. `erros_de_leitura`: o que não deu para ler (a peça 4 recusa: nunca "passou")."""

    raiz: Path                                     # a pasta principal
    momento: str
    entrada: Entrada | None = None
    arquivo_da_ordem: Path | None = None
    ordem: Ordem | None = None
    erros_de_leitura: list[str] = field(default_factory=list)
    extra: dict = field(default_factory=dict)      # o que os comandos da trava passam (o número do "pode", a ponta...)
    _livro: livro_.Livro | None = None
    _ligacao: tuple[str | None] | None = None
    _ordens: list | None = None

    def livro(self) -> livro_.Livro:
        """O Livro como está no ramo único (o que a gerente guardou). `GitFalhou` sobe."""
        if self._livro is None:
            texto = git.conteudo_no_commit(self.raiz, ordens_que_contam.RAMO_UNICO, livro_.CAMINHO)
            self._livro = livro_.Livro(texto or "")
        return self._livro

    def ligacao(self) -> str | None:
        """O commit em que a trava ligou (None: ainda não ligou). `GitFalhou` sobe."""
        if self._ligacao is None:
            self._ligacao = (ordens_que_contam.commit_da_ligacao(self.raiz),)
        return self._ligacao[0]

    def todas_as_ordens(self) -> list:
        """Todas as ordens que contam, de todas as pastas, lidas uma vez por pedido (a 14 e a 15 usam; P7)."""
        if self._ordens is None:
            from . import ordem_lida
            self._ordens = [ordem_lida.ler(g.texto, g.caminho)
                            for pasta in ordens_que_contam.todas_as_pastas_com_ordem(self.raiz)
                            for g in ordens_que_contam.ordens_da_pasta(self.raiz, pasta, self.ligacao())]
        return self._ordens
