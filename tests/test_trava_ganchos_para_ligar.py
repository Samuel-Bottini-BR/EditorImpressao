"""A configuração que liga a trava. O modelo dela (`ganchos-para-ligar.json`) tem o gancho que pega todas as ferramentas
que as peças conferem, e a ligação da trava o reconhece (a mesma leitura do `matcher` da peça 23 e das ordens que contam).
A do projeto (`.claude/settings.json`) tem de estar ligada: a trava foi ligada em 11/12/2026, a pedido do Samuel,
depois da D-968, e um teste avisa se ela for desligada (D-1062)."""

import json
from pathlib import Path

from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordens_que_contam

ARQUIVO = Path(__file__).resolve().parents[1] / "regras_dos_agentes" / "trava" / "ganchos-para-ligar.json"


def test_nao_pode_barrar_o_gancho_pega_todas_as_ferramentas_conferidas():
    dados = json.loads(ARQUIVO.read_text(encoding="utf-8"))
    matcher = dados["hooks"]["PreToolUse"][0]["matcher"]
    for f in eg.FERRAMENTAS_DE_ABRIR_AGENTE + eg.FERRAMENTAS_DE_EDITAR + eg.FERRAMENTAS_DA_CENTRAL:
        assert ordens_que_contam.matcher_pega(matcher, f), f
    assert ordens_que_contam.tem_o_gancho_de_abrir_agente(ARQUIVO.read_text(encoding="utf-8"))
    assert {"SessionStart", "SubagentStart"} <= set(dados["hooks"])


def test_tem_que_barrar_a_trava_esta_ligada():
    """D-1062 (14/12/2026): a trava dos agentes fica ligada. Falha se a configuração do projeto faltar ou não tiver o
    gancho que confere a abertura de agente. Até 14/12 este teste cobrava o contrário (`..._nao_esta_ligada_ainda`)."""
    projeto = Path(__file__).resolve().parents[1] / ".claude" / "settings.json"
    assert projeto.exists(), "a trava está desligada: falta a configuração do projeto (.claude/settings.json)"
    assert ordens_que_contam.tem_o_gancho_de_abrir_agente(projeto.read_text(encoding="utf-8")), (
        "a trava está desligada: a configuração do projeto não tem o gancho que confere a abertura de agente")
