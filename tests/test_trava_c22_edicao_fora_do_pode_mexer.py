"""Peça 22 (E02; D-956, D-965): a edição de um agente pela ferramenta de editar, fora do Pode mexer da sua ordem ou fora
da sua cópia, é barrada na hora; o agente sem ligação também; a gerente não é conferida aqui."""

import json

import pytest

from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import agentes
from regras_dos_agentes.trava.pecas import c22_edicao_fora_do_pode_mexer as c22
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    pr = Projeto(tmp_path)
    agentes.anotar_abertura(pr.raiz, CAMINHO, "implementador")
    agentes.ligar_nascimento(pr.raiz, "ag-1", "implementador")
    return pr


def _editar(p, arquivo, agent_id="ag-1"):
    entrada = {"hook_event_name": "PreToolUse", "tool_name": "Write", "tool_input": {"file_path": str(arquivo)}}
    if agent_id:
        entrada.update(agent_id=agent_id, agent_type="implementador")
    return c22.conferir(chamador.contexto_do_gancho(json.dumps(entrada), p.raiz))


def test_tem_que_barrar_fora_do_pode_mexer_fora_da_copia_e_agente_sem_ligacao(p):
    assert "fora do Pode mexer" in _editar(p, p.copia / "core" / "filtros.py")[0].motivo
    assert "fora da cópia" in _editar(p, p.raiz / "regras_dos_agentes" / "exemplo.py")[0].motivo
    assert "não está ligado" in _editar(p, p.copia / "regras_dos_agentes" / "exemplo.py", agent_id="ag-x")[0].motivo
    agentes.anotar_abertura(p.raiz, CAMINHO, "verificador")
    assert "ainda não nasceu" in c22.conferir(p.ctx_abrir(papel="verificador"))[0].motivo


def test_nao_pode_barrar_o_pode_mexer_na_propria_copia_e_a_gerente(p):
    assert _editar(p, p.copia / "regras_dos_agentes" / "exemplo.py") == []
    assert _editar(p, p.copia / "tests" / "test_exemplo.py") == []
    assert _editar(p, p.raiz / "docs" / "qualquer.md", agent_id=None) == []
