"""Peça 19 (furo 2; E20): a partida continua na história do ramo; um reset que a tira é barrado."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.pecas import c19_entrega_partida_na_historia as c19
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_reset_que_tira_a_partida(p):
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text("X = 2\n", encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py")
    git.commit_do_indice(p.copia, "volta anterior")
    volta = git.commit_completo(p.copia, "HEAD")
    p.gravar_ordem(p.ordem(cabecalho={"Commit de partida": f"`{volta[:8]}`"}))
    git._rodar_para_escrever(p.copia, "reset", "-q", "--hard", p.partida)
    assert "saiu da história" in c19.conferir(p.ctx_comando(eg.ENTREGAR))[0].motivo


def test_nao_pode_barrar_partida_na_historia(p):
    assert c19.conferir(p.ctx_comando(eg.ENTREGAR)) == []
