"""Peça 2 (E22; D-907): o papel existe e é o da ordem; o Workflow é recusado."""

import pytest

from regras_dos_agentes.trava.pecas import c02_papel as c02
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_papel_que_nao_existe_diferente_ou_workflow(p):
    assert "não existe" in c02.conferir(p.ctx_abrir(papel="layout"))[0].motivo
    assert "não é o da ordem" in c02.conferir(p.ctx_abrir(papel="verificador"))[0].motivo
    assert "não diz o papel" in c02.conferir(p.ctx_abrir(papel=None))[0].motivo
    assert "Workflow" in c02.conferir(p.ctx_abrir(ferramenta="Workflow"))[0].motivo


def test_nao_pode_barrar_o_papel_da_ordem(p):
    assert c02.conferir(p.ctx_abrir(papel="implementador")) == []
