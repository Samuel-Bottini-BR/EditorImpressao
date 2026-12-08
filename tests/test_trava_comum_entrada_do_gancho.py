"""A entrada do gancho (E10): o que não se lê não passa; cada pedido cai no momento certo."""

import json

import pytest

from regras_dos_agentes.trava.comum import entrada_do_gancho as eg


def _json(**k):
    return json.dumps(k)


def test_tem_que_barrar_entrada_que_nao_se_le():
    for ruim in ("não é json", "[1, 2]", _json(tool_name="Agent"), _json(tool_name="Edit", tool_input={})):
        with pytest.raises(eg.EntradaIlegivel):
            eg.ler(ruim)


def test_nao_pode_barrar_cada_pedido_no_seu_momento():
    a = eg.ler(_json(hook_event_name="PreToolUse", tool_name="Agent",
                     tool_input={"subagent_type": "implementador", "model": "opus", "effort": "medium",
                                 "prompt": "Ordem de serviço: `relatorios/x/ORDEM.md`"}))
    assert (a.momento, a.papel, a.modelo, a.esforco) == (eg.ABRIR_AGENTE, "implementador", "opus", "medium")
    e = eg.ler(_json(tool_name="Write", tool_input={"file_path": "D:/p/x.py"}, agent_id="ag1", agent_type="impl"))
    assert (e.momento, e.arquivo, e.agent_id) == (eg.EDITAR, "D:/p/x.py", "ag1")
    c = eg.ler(_json(tool_name="mcp__claude-artifacts__db_write",
                     tool_input={"slug": "f5e9efcb-3ac3-4e35-845a-ea51f84f7c04", "path": "conferencias/x"}))
    assert c.momento == eg.GRAVAR_NA_CENTRAL
    assert eg.ler(_json(tool_name="mcp__claude-artifacts__db_write", tool_input={"slug": "outra"})).momento is None
    assert eg.ler(_json(hook_event_name="SubagentStart", agent_id="ag1", agent_type="impl")).momento == eg.COMECO
    assert eg.ler(_json(tool_name="Read", tool_input={"file_path": "x"})).momento is None


def test_nao_pode_barrar_as_ordens_citadas_sem_repetir(tmp_path):
    texto = "Ordem de serviço: `relatorios/x/ORDEM.md`\n**Ordem de serviço:** relatorios/x/ORDEM.md\nOutra linha"
    assert eg.ordens_citadas(texto, tmp_path) == [(tmp_path / "relatorios/x/ORDEM.md").resolve()]
    assert eg.ordens_citadas("sem ordem nenhuma", tmp_path) == []
