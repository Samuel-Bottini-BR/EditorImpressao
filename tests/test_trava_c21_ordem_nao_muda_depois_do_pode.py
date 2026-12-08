"""Peça 21 (E27; D-956): a ordem não muda depois do "pode"; ao abrir, o disco é o guardado no ramo único."""

import pytest

from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import marcas
from regras_dos_agentes.trava.pecas import c21_ordem_nao_muda_depois_do_pode as c21
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def _com_pode(p):
    t = marcas.escrever(p.ordem_texto, CAMINHO, "Pode", "08/12/2026", "D-968")
    p.gravar_ordem(t)
    return t


def test_tem_que_barrar_palavra_mudada_depois_do_pode(p):
    t = _com_pode(p)
    p.gravar_ordem(t.replace("Uma ordem de prova, certa em tudo.", "Outra coisa."))
    assert "mudou depois" in c21.conferir(p.ctx_abrir())[0].motivo


def test_tem_que_barrar_disco_diferente_do_guardado(p):
    _com_pode(p)
    outra = marcas.escrever(p.ordem(Entrega="Outra entrega."), CAMINHO, "Pode", "08/12/2026", "D-968")
    p.gravar_ordem(outra, guardar=False)               # a marca bate com o disco, mas o disco não é o guardado
    assert "não é a guardada" in c21.conferir(p.ctx_abrir())[0].motivo


def test_tem_que_barrar_marcar_de_novo_com_o_mesmo_numero_e_ordem_ja_aberta(p):
    _com_pode(p)
    assert "já tem o" in c21.conferir(p.ctx_comando(eg.PODE, numero="D-968"))[0].motivo
    t = marcas.escrever((p.raiz / CAMINHO).read_text(encoding="utf-8"), CAMINHO, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(t)
    assert "já foi aberta" in c21.conferir(p.ctx_comando(eg.PODE, numero="D-970"))[0].motivo


def test_nao_pode_barrar_a_ordem_guardada_com_o_pode_e_a_primeira_marcacao(p):
    assert c21.conferir(p.ctx_comando(eg.PODE, numero="D-968")) == []
    _com_pode(p)
    assert c21.conferir(p.ctx_abrir()) == []
