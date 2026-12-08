"""Peça 12 (E30; D-926): o "sim" é um número só, cuja linha do Livro cita esta ordem."""

import pytest

from regras_dos_agentes.trava.pecas import c12_sim_do_samuel as c12
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_sim_de_outra_ordem_sem_numero_ou_com_dois(p):
    p.gravar_ordem(p.ordem(Plano="- **Completo:** x\n- **Sim do Samuel:** D-957"))
    assert "não cita esta ordem" in c12.conferir(p.ctx_abrir())[0].motivo
    p.gravar_ordem(p.ordem(Plano="- **Completo:** x\n- **Sim do Samuel:** espera o pode dele"))
    assert "0 números" in c12.conferir(p.ctx_abrir())[0].motivo
    p.gravar_ordem(p.ordem(Plano="- **Completo:** x\n- **Sim do Samuel:** D-968 e D-957"))
    assert "2 números" in c12.conferir(p.ctx_abrir())[0].motivo


def test_nao_pode_barrar_o_pode_que_cita_esta_ordem(p):
    assert c12.conferir(p.ctx_abrir()) == []
