"""A recusa de uma peça e a mensagem que a gerente lê ("Trava, conferência N: motivo. O que fazer.").
Pega o E10: recusa sem dizer qual conferência nem o que fazer. Teste: tests/test_trava_comum_recusa.py."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Recusa:
    """Uma recusa: o número da peça (1 a 23), o motivo e, quando houver, o que fazer."""

    peca: int
    motivo: str
    o_que_fazer: str = ""

    def __post_init__(self) -> None:
        if not 1 <= self.peca <= 99 or not self.motivo.strip():
            raise ValueError("recusa sem número de peça ou sem motivo")

    def linha(self) -> str:
        """A recusa em uma linha, terminada em ponto."""
        texto = f"Trava, conferência {self.peca}: {self.motivo.strip().rstrip('.')}."
        return texto + (f" {self.o_que_fazer.strip().rstrip('.')}." if self.o_que_fazer.strip() else "")


def mensagem(recusas: list[Recusa]) -> str:
    """Todas as recusas, uma por linha, na ordem das peças; vazio quando nenhuma peça recusou."""
    return "\n".join(r.linha() for r in sorted(recusas, key=lambda r: r.peca))
