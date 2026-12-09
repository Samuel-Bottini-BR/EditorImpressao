"""Peça 2 (E22; D-907, D-998): o papel existe, é o da ordem e lista as skills obrigatórias; o Workflow é recusado."""

import pytest

from regras_dos_agentes.trava.pecas import c02_papel as c02
from tests.trava_projeto_de_prova import Projeto

SKILLS = {"implementador": ["sem-gambiarra"], "verificador": ["sem-gambiarra", "conferir-a-entrega"]}


def dar_as_skills(pr):
    """O projeto de prova com os papéis listando as skills obrigatórias, e as skills existindo (D-998, volta 3)."""
    for papel, nomes in SKILLS.items():
        lista = "".join(f"  - {n}\n" for n in nomes)
        pr.repo.escrever(f".claude/agents/{papel}.md", f"---\nname: {papel}\nskills:\n{lista}---\n")
        for n in nomes:
            pr.repo.escrever(f".claude/skills/{n}/SKILL.md", f"---\nname: {n}\ndescription: x\n---\nx\n")
    pr.repo.commit("skills dos papéis")


@pytest.fixture
def p(tmp_path):
    """O projeto de prova deste teste."""
    pr = Projeto(tmp_path)
    dar_as_skills(pr)
    return pr


def test_tem_que_barrar_papel_que_nao_existe_diferente_ou_workflow(p):
    assert "não existe" in c02.conferir(p.ctx_abrir(papel="layout"))[0].motivo
    assert "não é o da ordem" in c02.conferir(p.ctx_abrir(papel="verificador"))[0].motivo
    assert "não diz o papel" in c02.conferir(p.ctx_abrir(papel=None))[0].motivo
    assert "Workflow" in c02.conferir(p.ctx_abrir(ferramenta="Workflow"))[0].motivo


def test_nao_pode_barrar_o_papel_da_ordem(p):
    assert c02.conferir(p.ctx_abrir(papel="implementador")) == []


def test_tem_que_barrar_d998_papel_sem_a_skill_obrigatoria_ou_com_skill_que_nao_existe(tmp_path):
    """D-998 (09/12/2026): o arquivo do papel lista no `skills:` as skills obrigatórias, e cada uma existe; senão o agente
    não abre (a documentação: skill que falta é pulada calada)."""
    pr = Projeto(tmp_path)                                           # o papel sem `skills:`
    r = [x for x in c02.conferir(pr.ctx_abrir()) if "sem-gambiarra" in x.motivo]
    assert r, "o papel de trabalho sem a skill sem-gambiarra abriu"
    pr.repo.escrever(".claude/agents/implementador.md", "---\nname: implementador\nskills: sem-gambiarra\n---\n")
    r = [x for x in c02.conferir(pr.ctx_abrir()) if "não existe" in x.motivo]
    assert r, "o papel com uma skill que não existe abriu"


def test_nao_pode_barrar_d998_conferente_com_as_duas_skills(p):
    """Não pode barrar: d998 conferente com as duas skills."""
    p.gravar_ordem(p.ordem(cabecalho={"Papel do agente": "verificador"}))
    assert c02.conferir(p.ctx_abrir(papel="verificador")) == []
