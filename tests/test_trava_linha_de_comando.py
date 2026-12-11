"""O caminho inteiro da trava, pela linha de comando de verdade (num projeto de prova): o "pode", abrir o agente pelo
gancho (a marca Aberta e a ligação do agente), a edição na hora, a entrega e o fechamento. Nenhuma peça de mentira."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import marcas
from regras_dos_agentes.trava.pecas import c10_decisoes_do_livro as c10
from regras_dos_agentes.trava.pecas import c11_erros_possiveis as c11
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.test_trava_c02_papel import dar_as_skills
from tests.trava_projeto_de_prova import Projeto

RAIZ_DO_CODIGO = Path(__file__).resolve().parents[1]
PROVA = "tests/test_decisoes_exemplo.py"


def _rodar(p, *args, entrada=""):
    ambiente = dict(os.environ, PYTHONPATH=str(RAIZ_DO_CODIGO))
    return subprocess.run([sys.executable, "-m", "regras_dos_agentes.trava", *args], cwd=str(p.raiz), input=entrada,
                          capture_output=True, text=True, encoding="utf-8", env=ambiente)


@pytest.fixture
def p(tmp_path):
    """O projeto de prova deste teste."""
    pr = Projeto(tmp_path)
    ctx = pr.ctx_abrir()
    decisoes = "\n".join(c10.linha_certa(ctx.livro(), n) for n in ("D-605", "D-957"))
    pode_mexer = ctx.ordem.lista("Pode mexer").caminhos + [f"novo:{PROVA}"]      # a prova das decisões (D-1008)
    erros = "\n".join(c11.linhas_dos_erros(pode_mexer, "regras dos agentes", pr.copia))
    # A ordem certa da volta 3 (D-996, D-997, D-1005): o Plano numerado, o tipo de prova e as páginas de teste.
    pr.repo.escrever("gabarito/lista.json", json.dumps({"paginas": {"palatino_p005": {}}}))
    dar_as_skills(pr)                                                # o papel com as skills obrigatórias (D-998)
    pr.ordem_texto = pr.ordem(**{"Decisões": decisoes, "Erros possíveis deste serviço": erros,
                                 "Prova que falha antes e passa depois": "- **Tipo de prova:** teste\n- `tests/test_exemplo.py`",
                                 "Plano": "- **Completo:**\n  1. escrever e testar.\n- **Resumo:** x\n"
                                          "- **Sim do Samuel:** D-968",
                                 "Páginas de teste": "- palatino_p005: não deve mudar",
                                 "Pode mexer": "\n".join(f"- `{c}`" for c in pode_mexer)})
    pr.gravar_ordem(pr.ordem_texto)
    return pr


def _abrir_json(papel="implementador"):
    return json.dumps({"hook_event_name": "PreToolUse", "tool_name": "Agent",
                       "tool_input": {"subagent_type": papel, "model": "opus", "effort": "medium",
                                      "prompt": f"Ordem de serviço: `{CAMINHO}`"}})


def test_nao_pode_barrar_o_caminho_inteiro_de_uma_ordem_certa(p):
    """O caminho inteiro de uma ordem certa passa. Mudado pela D-1023 (09/12/2026): o trabalho do agente é guardado no
    commit "Item 1 do plano" (D-996) e traz a prova de cada decisão da ordem (D-1008); e a entrega grava a lista "ao
    redor" (D-1015)."""
    r = _rodar(p, "pode", CAMINHO, "D-968")
    assert r.returncode == 0, r.stderr
    p.repo.commit("guarda o pode")
    r = _rodar(p, "gancho", entrada=_abrir_json())
    assert r.returncode == 0, r.stderr
    assert marcas.ler((p.raiz / CAMINHO).read_text(encoding="utf-8"), CAMINHO).tem("Aberta")
    p.repo.commit("guarda a marca aberta")
    nasce = json.dumps({"hook_event_name": "SubagentStart", "agent_id": "ag-1", "agent_type": "implementador"})
    assert _rodar(p, "gancho", entrada=nasce).returncode == 0
    editar = json.dumps({"hook_event_name": "PreToolUse", "tool_name": "Edit", "agent_id": "ag-1",
                         "tool_input": {"file_path": str(p.copia / "regras_dos_agentes" / "exemplo.py")}})
    assert _rodar(p, "gancho", entrada=editar).returncode == 0
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 2\n", encoding="utf-8")
    (p.copia / PROVA).parent.mkdir(exist_ok=True)
    (p.copia / PROVA).write_text("def test_d605():\n    \"\"\"D-605.\"\"\"\n\n\ndef test_d957():\n    \"\"\"D-957.\"\"\"\n",
                                 encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py", PROVA)
    git.commit_do_indice(p.copia, "Item 1 do plano: o trabalho do agente")
    r = _rodar(p, "entregar", CAMINHO)
    assert r.returncode == 0, r.stderr
    ponta = git.commit_completo(p.copia, "HEAD")
    assert (p.raiz / "relatorios" / "trabalho-de-prova" / f"ao-redor-{ponta[:8]}.txt").is_file()
    p.repo.commit("guarda a entrega")
    git._rodar_para_escrever(p.raiz, "merge", "-q", "--no-edit", "prova-2026-12-08")
    r = _rodar(p, "fechar", CAMINHO)
    assert r.returncode == 0, r.stderr
    assert list(marcas.ler((p.raiz / CAMINHO).read_text(encoding="utf-8"), CAMINHO).valores) == [
        "Pode", "Aberta", "Entregue", "Fechada"]


def test_tem_que_barrar_abrir_sem_o_pode_e_editar_fora_do_pode_mexer(p):
    r = _rodar(p, "gancho", entrada=_abrir_json())
    assert r.returncode == 2 and "conferência 21" in r.stderr
    assert not marcas.ler((p.raiz / CAMINHO).read_text(encoding="utf-8"), CAMINHO).tem("Aberta")
    assert _rodar(p, "pode", CAMINHO, "D-957").returncode == 2           # o "pode" não é o "sim" desta ordem
    assert _rodar(p, "gancho", entrada="não é json").returncode == 2


def test_tem_que_barrar_entrada_ilegivel_e_ferramenta_qualquer_passa(p):
    assert _rodar(p, "gancho", entrada="{").returncode == 2
    ler = json.dumps({"hook_event_name": "PreToolUse", "tool_name": "Read", "tool_input": {"file_path": "x"}})
    assert _rodar(p, "gancho", entrada=ler).returncode == 0
