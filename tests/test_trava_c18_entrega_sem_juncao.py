"""Peça 18 (furo 1; E20; D-930): nenhuma junção no ramo do agente depois da partida."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.pecas import c18_entrega_sem_juncao as c18
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_juncao_feita_pelo_agente(p):
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 2\n", encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py")
    git.commit_do_indice(p.copia, "trabalho")
    git._rodar_para_escrever(p.copia, "merge", "-q", "--no-edit", "obra-2026-10-26")   # o ramo único andou (a ordem)
    assert "junção" in c18.conferir(p.ctx_comando(eg.ENTREGAR))[0].motivo


def test_nao_pode_barrar_ramo_sem_juncao(p):
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 2\n", encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py")
    git.commit_do_indice(p.copia, "trabalho")
    assert c18.conferir(p.ctx_comando(eg.ENTREGAR)) == []
