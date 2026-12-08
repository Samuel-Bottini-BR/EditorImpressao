"""A recusa da trava (D-957): diz a conferência, o motivo e o que fazer; nunca uma recusa muda."""

import pytest

from regras_dos_agentes.trava.comum.recusa import Recusa, mensagem


def test_tem_que_barrar_recusa_sem_motivo_ou_sem_peca():
    with pytest.raises(ValueError):
        Recusa(1, "   ")
    with pytest.raises(ValueError):
        Recusa(0, "sem número")


def test_nao_pode_barrar_mensagem_com_todas_na_ordem_das_pecas():
    texto = mensagem([Recusa(14, "arquivo em comum com outra ordem", "espere a outra fechar"),
                      Recusa(1, "o pedido não cita ordem")])
    assert texto.split("\n") == [
        "Trava, conferência 1: o pedido não cita ordem.",
        "Trava, conferência 14: arquivo em comum com outra ordem. espere a outra fechar.",
    ]
    assert mensagem([]) == ""
