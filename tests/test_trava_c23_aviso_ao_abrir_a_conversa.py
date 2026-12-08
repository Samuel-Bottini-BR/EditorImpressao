"""Peça 23 (E11, E10; D-956): a linha do começo da conversa diz "ligada" só quando o gancho está na configuração e o
comando dele, rodado de verdade, recusa o pedido errado de prova pela conferência 1."""

import json
import sys
from pathlib import Path

import pytest

from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum.contexto import Contexto
from regras_dos_agentes.trava.pecas import c23_aviso_ao_abrir_a_conversa as c23
from tests.trava_projeto_de_prova import Projeto

RAIZ_DO_CODIGO = Path(__file__).resolve().parents[1]


@pytest.fixture
def p(tmp_path, monkeypatch):
    monkeypatch.setenv("PYTHONPATH", str(RAIZ_DO_CODIGO))
    return Projeto(tmp_path)


def _configurar(p, comando):
    gancho = {"hooks": {"PreToolUse": [{"matcher": "Agent", "hooks": [{"type": "command", "command": comando}]}]}}
    (p.raiz / ".claude").mkdir(exist_ok=True)
    (p.raiz / ".claude" / "settings.json").write_text(json.dumps(gancho), encoding="utf-8")


def test_tem_que_barrar_sem_gancho_ou_com_comando_que_nao_barra_a_linha_diz_desligada(p):
    ctx = Contexto(p.raiz, eg.COMECO)
    assert c23.linha(ctx).startswith("TRAVA DESLIGADA")
    _configurar(p, f'"{sys.executable}" -c "pass"')
    assert c23.linha(ctx).startswith("TRAVA DESLIGADA")
    assert c23.conferir(ctx) == []                       # avisa, nunca barra


def test_nao_pode_barrar_a_trava_ligada_de_verdade(p):
    _configurar(p, f'"{sys.executable}" -m regras_dos_agentes.trava gancho')
    assert c23.linha(Contexto(p.raiz, eg.COMECO)).startswith("Trava ligada")
