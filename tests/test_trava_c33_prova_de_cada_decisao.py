"""Peça 33 (E12; D-1008): na entrega da ordem que muda o programa, cada decisão tem um teste de decisão que a cita."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from tests.trava_projeto_de_prova import Projeto

PROVA = "tests/test_decisoes_exemplo.py"


@pytest.fixture
def p(tmp_path):
    """O projeto de prova; a ordem muda `regras_dos_agentes/exemplo.py` e tem as Decisões D-605 e D-957."""
    return Projeto(tmp_path)


def _prova(p, texto):
    """O teste de decisão guardado no ramo da ordem."""
    (p.copia / PROVA).parent.mkdir(parents=True, exist_ok=True)
    (p.copia / PROVA).write_text(texto, encoding="utf-8")
    git.adicionar(p.copia, PROVA)
    git.commit_do_indice(p.copia, "Item 1 do plano: as provas")


def test_tem_que_barrar_d1008_decisao_sem_o_seu_teste(p):
    """D-1008 (09/12/2026): "Ordem que muda o programa com uma decisão sem teste citando o número é recusada na entrega"
    (pelo chamador: a peça 33 é nova). O D-6050 não cita o D-605."""
    _prova(p, "def test_d605_x():\n    \"\"\"D-6050.\"\"\"\n\n\ndef test_d957_y():\n    \"\"\"D-957.\"\"\"\n")
    r = [x for x in chamador.rodar(p.ctx_comando(eg.ENTREGAR)) if "test_decisoes" in x.motivo and "D-605" in x.motivo]
    assert r, "a entrega passou com a D-605 sem teste"


def test_nao_pode_barrar_d1008_cada_decisao_com_o_seu_teste_e_trabalho_sem_programa(p):
    """Cada decisão citada num teste de decisão passa; e a ordem que não muda o programa não é conferida."""
    from regras_dos_agentes.trava.pecas import c33_prova_de_cada_decisao as c33
    _prova(p, "def test_d605_x():\n    \"\"\"D-605.\"\"\"\n\n\ndef test_d957_y():\n    \"\"\"D-957.\"\"\"\n")
    assert c33.conferir(p.ctx_comando(eg.ENTREGAR)) == []
    p.gravar_ordem(p.ordem(**{"Pode mexer": "- `relatorios/trabalho-de-prova/`"}))
    assert c33.conferir(p.ctx_comando(eg.ENTREGAR)) == []
