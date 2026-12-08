"""Peça 23 (E11, E10; D-956; conferência da trava, G4 e M3): a linha diz "ligada" só quando o comando de verdade, rodado
no Git Bash como o Claude Code roda, barra o pedido errado (conferência 1) e a edição de prova (conferência 22)."""

import json
import venv
from pathlib import Path

import pytest

from regras_dos_agentes.trava.comum import comando_do_gancho as cg
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum.contexto import Contexto
from regras_dos_agentes.trava.pecas import c23_aviso_ao_abrir_a_conversa as c23
from tests.trava_projeto_de_prova import Projeto

RAIZ_DO_CODIGO = Path(__file__).resolve().parents[1]


@pytest.fixture
def p(tmp_path, monkeypatch):
    monkeypatch.setenv("PYTHONPATH", str(RAIZ_DO_CODIGO))
    pr = Projeto(tmp_path)
    venv.create(pr.raiz / ".venv", with_pip=False)                  # o Python do projeto de prova, de verdade
    return pr


def _configurar(p, dados):
    (p.raiz / ".claude").mkdir(exist_ok=True)
    (p.raiz / ".claude" / "settings.json").write_text(json.dumps(dados), encoding="utf-8")


def test_tem_que_barrar_sem_gancho_ou_com_comando_que_nao_barra_a_linha_diz_desligada(p):
    ctx = Contexto(p.raiz, eg.COMECO)
    assert c23.linha(ctx).startswith("TRAVA DESLIGADA")
    falso = {"hooks": {"PreToolUse": [{"matcher": "Agent", "hooks": [{"type": "command", "command": "exit 0"}]}]}}
    _configurar(p, falso)
    assert c23.linha(ctx).startswith("TRAVA DESLIGADA")
    assert c23.conferir(ctx) == []                       # avisa, nunca barra


def test_nao_pode_barrar_a_configuracao_de_verdade_liga_a_trava(p):
    _configurar(p, cg.configuracao())                    # a mesma do ganchos-para-ligar.json, com o $CLAUDE_PROJECT_DIR
    texto = c23.linha(Contexto(p.raiz, eg.COMECO))
    assert texto.startswith("Trava ligada") and "conferência 22" in texto, texto
