"""As provas do acréscimo do Samuel à trava (01/12, D-918): o resumo da Central cita todas as seções e tabelas.

Palavras dele: "o resumo que vem para mim na Central tem que citar todas as seções e tabelas do relatório que ele
resume. Se o relatório tem cinco tabelas e o resumo fala de quatro, a trava recusa e mostra qual ficou de fora. Motivo:
ontem a ordem do inventário estava completa nos 16 campos e mesmo assim o resumo deixou a tabela 5 inteira de fora".

A prova de verdade: a aba do inventário gravada em 30/11 (`docs/plano/central/conferencias/juncao-inventario.json`)
contra o relatório dela (`relatorios/juncao-dos-ramos-2026-11-30/inventario.md`), os dois lidos sem mudar. A entrada
do gancho segue o que a gerente descreveu da ferramenta `ArtifactData` (resposta P3, 01/12): `action`, `url`,
`collection`, `doc_id`, `data` ou `file_path`; no `batch`, `writes`; no `str_replace`, `field`.
"""

from __future__ import annotations

import copy
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from regras_dos_agentes import ordem

RAIZ = Path(__file__).resolve().parents[1]
RELATORIO = "relatorios/juncao-dos-ramos-2026-11-30/inventario.md"
ABA_DE_30_11 = RAIZ / "docs/plano/central/conferencias/juncao-inventario.json"
URL = "https://claude.ai/artifact/XNFrsdVR7q4K8cBcxNftZy"


def _aba_de_30_11() -> dict:
    return json.loads(ABA_DE_30_11.read_text(encoding="utf-8"))


def _aba_certa() -> dict:
    """A mesma aba, com um parágrafo que cita as seis seções: duas pelo nome (a1), quatro pelo número (a2)."""
    aba = _aba_de_30_11()
    aba["resumo"]["paragrafos"].append(
        "O relatório tem seis partes: o que vem igual (tabela 1), os 47 programinhas (tabela 2), a pasta da triagem, "
        "o que está solto na pasta principal (tabela 4), a segunda cópia do plano, que fica fora do git (tabela 5), e o "
        "resultado da conferência por outro agente.")
    return aba


def test_o_resumo_de_30_11_e_recusado_pela_tabela_5():
    r = ordem.conferir_resumo(RAIZ / RELATORIO, _aba_de_30_11())
    assert not r.passou
    assert any("Tabela 5 — segunda cópia do plano" in x for x in r.recusas), r.recusas


def test_um_resumo_certo_do_mesmo_relatorio_passa():
    r = ordem.conferir_resumo(RAIZ / RELATORIO, _aba_certa())
    assert r.passou, r.recusas


def test_parecido_nao_basta():
    """"cópia" e "plano" soltos (estão no resumo de 30/11) não citam "segunda cópia do plano"; "tabela 50" não é a 5."""
    aba = _aba_certa()
    aba["resumo"]["paragrafos"][-1] = aba["resumo"]["paragrafos"][-1].replace(
        "a segunda cópia do plano, que fica fora do git (tabela 5)", "a tabela 50")
    r = ordem.conferir_resumo(RAIZ / RELATORIO, aba)
    assert [x for x in r.recusas if "Tabela 5" in x], r.recusas


def test_as_secoes_do_relatorio():
    secoes = ordem.secoes_do_relatorio((RAIZ / RELATORIO).read_text(encoding="utf-8"))
    assert [s.numero for s in secoes] == ["tabela 1", "tabela 2", "tabela 3", "tabela 4", "tabela 5", None]
    assert secoes[4].nome == "segunda copia do plano"     # sem acento, sem o código e o que está entre parênteses


# ----------------------------------------------------------------------------------------------------------------------
# O gancho sobre a gravação na Central
# ----------------------------------------------------------------------------------------------------------------------

def _gravar(doc: dict, **mais) -> str:
    dados = {"action": "set", "url": URL, "collection": "conferencias", "doc_id": "juncao-inventario", "data": doc}
    dados.update(mais)
    return json.dumps({"hook_event_name": "PreToolUse", "tool_name": "ArtifactData", "tool_input": dados})


def _com_relatorio(aba: dict) -> dict:
    aba = copy.deepcopy(aba)
    aba[ordem.CAMPO_DO_RELATORIO] = RELATORIO
    return aba


def test_gravar_o_resumo_de_30_11_e_barrado():
    codigo, msg = ordem.gancho(_gravar(_com_relatorio(_aba_de_30_11())), RAIZ)
    assert codigo == 2 and "Tabela 5 — segunda cópia do plano" in msg, msg


def test_gravar_o_resumo_certo_passa():
    codigo, msg = ordem.gancho(_gravar(_com_relatorio(_aba_certa())), RAIZ)
    assert codigo == 0, msg


def test_resumo_sem_dizer_o_relatorio_e_barrado_e_nenhum_com_motivo_passa():
    codigo, msg = ordem.gancho(_gravar(_aba_certa()), RAIZ)
    assert codigo == 2 and "diga qual relatório este resumo resume" in msg
    aba = _aba_certa()
    aba[ordem.CAMPO_DO_RELATORIO] = "nenhum: esta aba é uma pergunta solta, sem relatório"
    assert ordem.gancho(_gravar(aba), RAIZ)[0] == 0
    aba[ordem.CAMPO_DO_RELATORIO] = "nenhum"
    assert ordem.gancho(_gravar(aba), RAIZ)[0] == 2


def test_gravar_por_arquivo(tmp_path):
    arquivo = tmp_path / "aba.json"
    arquivo.write_text(json.dumps(_com_relatorio(_aba_de_30_11()), ensure_ascii=False), encoding="utf-8")
    dados = json.loads(_gravar({}))
    del dados["tool_input"]["data"]
    dados["tool_input"]["file_path"] = str(arquivo)
    codigo, msg = ordem.gancho(json.dumps(dados), RAIZ)
    assert codigo == 2 and "Tabela 5" in msg, msg


def test_batch_com_resposta_e_aba():
    resposta = {"op": "set", "collection": "respostas", "doc_id": "r1", "data": {"opcao": "1", "comentario": "ok"}}
    certa = {"op": "set", "collection": "conferencias", "doc_id": "a", "data": _com_relatorio(_aba_certa())}
    errada = {"op": "set", "collection": "conferencias", "doc_id": "b", "data": _com_relatorio(_aba_de_30_11())}
    base = {"action": "batch", "url": URL}
    entrada = lambda w: json.dumps({"tool_name": "ArtifactData", "tool_input": dict(base, writes=w)})  # noqa: E731
    assert ordem.gancho(entrada([resposta, certa]), RAIZ)[0] == 0
    codigo, msg = ordem.gancho(entrada([resposta, errada]), RAIZ)
    assert codigo == 2 and "aba b" in msg and "Tabela 5" in msg


@pytest.mark.parametrize("dados", [
    {"action": "set", "url": URL, "collection": "respostas", "doc_id": "r", "data": {"gerente": "lido", "lida": True}},
    {"action": "set", "url": URL, "collection": "ordens", "doc_id": "o", "data": {"estado": "feita", "resposta": "x"}},
    {"action": "set", "url": URL, "collection": "conferencias", "doc_id": "c", "data": {"ordem": 3}},
    {"action": "get", "url": URL, "collection": "conferencias", "doc_id": "c"},
    {"action": "delete", "url": URL, "collection": "conferencias", "doc_id": "c"},
    # MUDOU NA VOLTA 5 (M-v4-3, escolha da gerente): o `nome` é o título da aba, que o Samuel lê; trocar só ele passou a
    # pedir a aba inteira. O pedaço que passa é o de um campo que ele não lê (a `origem`).
    {"action": "str_replace", "url": URL, "collection": "conferencias", "doc_id": "c", "field": "origem",
     "old_str": "a", "new_str": "b"},
    {"action": "set", "url": "https://claude.ai/artifact/outra", "collection": "conferencias", "doc_id": "c",
     "data": {"resumo": {"titulo": "x"}}},
], ids=["resposta", "ordem", "aba-sem-resumo", "leitura", "apagar", "trocar-a-origem", "outra-pagina"])
def test_o_que_nao_e_resumo_passa(dados):
    codigo, msg = ordem.gancho(json.dumps({"tool_name": "ArtifactData", "tool_input": dados}), RAIZ)
    assert codigo == 0, msg


def test_trocar_pedaco_do_resumo_e_barrado_e_gravacao_ilegivel_com_resumo_tambem():
    dados = {"action": "str_replace", "url": URL, "collection": "conferencias", "doc_id": "c",
             "field": "resumo.paragrafos", "old_str": "a", "new_str": "b"}
    assert ordem.gancho(json.dumps({"tool_name": "ArtifactData", "tool_input": dados}), RAIZ)[0] == 2
    dados = {"action": "set", "url": URL, "collection": "conferencias", "doc_id": "c", "file_path": "nao/existe/resumo.json"}
    codigo, msg = ordem.gancho(json.dumps({"tool_name": "ArtifactData", "tool_input": dados}), RAIZ)
    assert codigo == 2 and "não deu para ler o arquivo" in msg


def test_o_gancho_de_verdade_barra_o_resumo_de_30_11():
    """A linha do .claude/settings.json, rodada pelo Git Bash (como o Claude Code roda), com a entrada do ArtifactData."""
    config = json.loads((RAIZ / ".claude" / "settings.json").read_text(encoding="utf-8"))
    entrada = config["hooks"]["PreToolUse"][0]
    assert "ArtifactData" in entrada["matcher"].split("|")
    bash = next((c for c in (shutil.which("bash"), r"C:\Program Files\Git\bin\bash.exe")
                 if c and Path(c).exists() and "System32" not in c), None)
    assert bash, "Git Bash não encontrado"
    ambiente = dict(os.environ, CLAUDE_PROJECT_DIR=str(RAIZ).replace("\\", "/"))
    r = subprocess.run([bash, "-c", entrada["hooks"][0]["command"]],
                       input=_gravar(_com_relatorio(_aba_de_30_11())).encode("utf-8"), capture_output=True,
                       env=ambiente, timeout=120)
    assert r.returncode == 2 and "Tabela 5" in r.stderr.decode("utf-8", "replace")
    r = subprocess.run([bash, "-c", entrada["hooks"][0]["command"]],
                       input=_gravar(_com_relatorio(_aba_certa())).encode("utf-8"), capture_output=True,
                       env=ambiente, timeout=120)
    assert r.returncode == 0, r.stderr.decode("utf-8", "replace")
