"""Peça 1 (E02): o pedido cita uma ordem, e só uma, numa pasta de trabalho de relatorios/ (D-936)."""

import pytest

from regras_dos_agentes.trava.pecas import c01_ordem_citada as c01
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_sem_ordem_com_duas_e_fora_do_lugar(p):
    assert "não cita" in c01.conferir(p.ctx_abrir(prompt="Faça o serviço."))[0].motivo
    duas = f"Ordem de serviço: `{CAMINHO}`\nOrdem de serviço: `relatorios/outro/ORDEM.md`"
    assert "2 ordens" in c01.conferir(p.ctx_abrir(prompt=duas))[0].motivo
    p.gravar_ordem(p.ordem(), "relatorios/ORDEM-solta.md")
    assert "pasta de trabalho" in c01.conferir(p.ctx_abrir(prompt="Ordem de serviço: `relatorios/ORDEM-solta.md`"))[0].motivo
    p.gravar_ordem(p.ordem(), "relatorios/trabalho-de-prova/pedido.md")
    r = c01.conferir(p.ctx_abrir(prompt="Ordem de serviço: `relatorios/trabalho-de-prova/pedido.md`"))
    assert "não é ordem" in r[0].motivo


def test_nao_pode_barrar_ORDEM_e_ORDEM_volta_na_pasta_de_trabalho(p):
    assert c01.conferir(p.ctx_abrir()) == []
    p.gravar_ordem(p.ordem(), "relatorios/trabalho-de-prova/ORDEM-volta2.md")
    assert c01.conferir(p.ctx_abrir(prompt="Ordem de serviço: `relatorios/trabalho-de-prova/ORDEM-volta2.md`")) == []
