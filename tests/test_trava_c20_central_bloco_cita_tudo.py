"""Peça 20 (C0-ger-1; D-918, D-928, D-939, D-947): o bloco da aba cita cada seção e cada tabela do relatório."""

import json

import pytest

from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.pecas import c20_central_bloco_cita_tudo as c20
from tests.trava_projeto_de_prova import Projeto

RELATORIO = "relatorios/trabalho-de-prova/relatorio.md"
TEXTO = ("# Relatório\n\n## Resumo\nx\n\n## 1. A lista\n\n### Tabela 1 — Ao abrir\n\n### Tabela 2 — Na ordem\n\n"
         "## 2. O que sai\n\n### Tabela 3 — O que sai\n\n### Tabela 4 — O resto\n\n### Tabela 5 — Os 756 arquivos\n")


@pytest.fixture
def p(tmp_path):
    pr = Projeto(tmp_path)
    pr.repo.escrever(RELATORIO, TEXTO)
    return pr


def _gravar(p, dados, ferramenta="mcp__claude-artifacts__db_write"):
    entrada = {"hook_event_name": "PreToolUse", "tool_name": ferramenta,
               "tool_input": {"slug": "f5e9efcb-3ac3-4e35-845a-ea51f84f7c04", "path": "conferencias/aba", **dados}}
    return c20.conferir(chamador.contexto_do_gancho(json.dumps(entrada), p.raiz))


def _aba(linhas, relatorio=RELATORIO):
    return {"data": {"arquivo_do_relatorio": relatorio, "resumo": {"blocos": [{"titulo": "O que o relatório tem",
                                                                              "linhas": linhas}]}}}


def test_tem_que_barrar_bloco_sem_a_tabela_5_intervalo_e_pedaco(p):
    r = _gravar(p, _aba(["seções 1 e 2", "Tabelas 1, 2, 3 e 4"]))
    assert "tabela 5" in r[0].motivo
    assert "tabela 2" in _gravar(p, _aba(["seções 1 e 2", "Tabelas 1 a 5"]))[0].motivo   # o intervalo só cita 1 e 5
    assert "pedaço" in _gravar(p, {"old_str": "blocos", "new_str": "x"},
                               ferramenta="mcp__claude-artifacts__db_str_replace")[0].motivo
    assert "não diz qual relatório" in _gravar(p, {"data": {"resumo": {}}})[0].motivo


def test_nao_pode_barrar_bloco_que_cita_tudo_e_nenhum_com_motivo(p):
    assert _gravar(p, _aba(["Seção 1: a lista", "Seção 2: o que sai", "Tabela 1", "Tabela 2", "Tabelas 3, 4 e 5"])) == []
    assert _gravar(p, _aba([], relatorio="nenhum: a aba só tem perguntas soltas")) == []
    assert _gravar(p, {"old_str": "o resumo do alto", "new_str": "y"},
                   ferramenta="mcp__claude-artifacts__db_str_replace") == []


def _entrada(p, ferramenta, dados):
    entrada = {"hook_event_name": "PreToolUse", "tool_name": ferramenta,
               "tool_input": {"slug": "f5e9efcb-3ac3-4e35-845a-ea51f84f7c04", **dados}}
    return c20.conferir(chamador.contexto_do_gancho(json.dumps(entrada), p.raiz))


def test_tem_que_barrar_g3_os_jeitos_reais_de_gravar_a_central(p, tmp_path):
    """Conferência da trava, G3 (08/12): a aba sem a Tabela 5 passava quando gravada em lote (`ops`, como as
    ferramentas de hoje gravam), com `collection`+`doc_id`, ou no `batch` antigo com `file_path` (para_a_central.py)."""
    aba = _aba(["seções 1 e 2", "Tabelas 1, 2, 3 e 4"])["data"]
    lote = {"ops": [{"op": "set", "path": "conferencias/aba", "data": aba}]}
    assert "tabela 5" in _entrada(p, "mcp__claude-artifacts__db_write", lote)[0].motivo
    antigo = {"action": "set", "collection": "conferencias", "doc_id": "aba", "data": aba}
    assert "tabela 5" in _entrada(p, "ArtifactData", antigo)[0].motivo
    arquivo = tmp_path / "aba.json"
    arquivo.write_text(json.dumps(aba), encoding="utf-8")
    batch = {"action": "batch", "ops": [{"op": "set", "collection": "conferencias", "doc_id": "aba",
                                         "file_path": str(arquivo)}]}
    assert "tabela 5" in _entrada(p, "ArtifactData", batch)[0].motivo
    sem_motivo = {"ops": [{"op": "set", "path": "conferencias/aba", "data": {"arquivo_do_relatorio": "nenhum:"}}]}
    assert _entrada(p, "mcp__claude-artifacts__db_write", sem_motivo)


def test_nao_pode_barrar_g3_o_lote_certo_e_outra_colecao(p):
    aba = _aba(["Seção 1", "Seção 2", "Tabelas 1, 2, 3, 4 e 5"])["data"]
    lote = {"ops": [{"op": "set", "path": "conferencias/aba", "data": aba},
                    {"op": "merge", "path": "respostas/x", "ifVersion": 2, "data": {"lida": True}}]}
    assert _entrada(p, "mcp__claude-artifacts__db_write", lote) == []



def test_tem_que_barrar_n3_nenhum_com_motivo_que_e_enchimento(p):
    """Conferência da volta 2 da trava, N3 (08/12/2026): o motivo do "nenhum" tinha regra própria (4 letras bastavam);
    agora é a regra única do motivo (`formulario.motivo_vazio`): "idem" e "abcd" não são motivo."""
    for motivo in ("nenhum: idem", "nenhum: abcd", "nenhum (ver acima)"):
        r = _gravar(p, _aba([], relatorio=motivo))
        assert any("sem o motivo" in x.motivo for x in r), f"\"{motivo}\" passou como motivo: {r}"


def test_tem_que_barrar_n4_gravacao_com_caminho_que_nao_se_le(p):
    """Conferência da volta 2 da trava, N4 (08/12/2026): "/conferencias/aba" e `collection` sem o documento passavam sem
    conferir. O primeiro agora é lido (sem as barras das pontas) e conferido; o que não se lê é recusado."""
    aba = _aba(["seções 1 e 2", "Tabelas 1, 2, 3 e 4"])["data"]
    r = _entrada(p, "mcp__claude-artifacts__db_write", {"ops": [{"op": "set", "path": "/conferencias/aba", "data": aba}]})
    assert any("tabela 5" in x.motivo for x in r), f"\"/conferencias/aba\" passou sem conferir: {r}"
    for dados in ({"action": "set", "collection": "conferencias", "data": aba},
                  {"ops": [{"op": "set", "path": "", "data": aba}]}):
        r = _entrada(p, "ArtifactData", dados)
        assert any("caminho" in x.motivo for x in r), f"gravação sem caminho que se lê passou: {dados} → {r}"


def test_nao_pode_barrar_n3_n4_nenhum_com_motivo_de_verdade_e_caminho_com_barra(p):
    """Não pode barrar: n3 n4 nenhum com motivo de verdade e caminho com barra."""
    assert _gravar(p, _aba([], relatorio="nenhum (a aba só tem as perguntas soltas)")) == []
    aba = _aba(["Seção 1", "Seção 2", "Tabelas 1, 2, 3, 4 e 5"])["data"]
    assert _entrada(p, "mcp__claude-artifacts__db_write", {"ops": [{"op": "set", "path": "/conferencias/aba/",
                                                                     "data": aba}]}) == []
