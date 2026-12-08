"""A configuração que liga a trava (guardada à parte até o teste do Samuel, D-968): o gancho pega todas as ferramentas que
as peças conferem, e a ligação da trava a reconhece (a mesma leitura do `matcher` da peça 23 e das ordens que contam)."""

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


def test_tem_que_barrar_nao_esta_ligada_ainda():
    projeto = Path(__file__).resolve().parents[1] / ".claude" / "settings.json"
    if projeto.exists():
        assert not ordens_que_contam.tem_o_gancho_de_abrir_agente(projeto.read_text(encoding="utf-8")), (
            "a trava só é ligada depois do teste do Samuel (D-968)")
