"""Peça 17 (E02): na entrega, o ramo só mudou arquivos do Pode mexer (também o que foi gravado rodando um programa)."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.pecas import c17_entrega_so_pode_mexer as c17
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def _gravar_no_ramo(p, caminho, texto):
    destino = p.copia / caminho
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    git.adicionar(p.copia, caminho)
    git.commit_do_indice(p.copia, f"grava {caminho}")


def test_tem_que_barrar_arquivo_fora_do_pode_mexer(p):
    _gravar_no_ramo(p, "core/filtros.py", "mexido\n")
    assert "core/filtros.py" in c17.conferir(p.ctx_comando(eg.ENTREGAR))[0].motivo


def test_nao_pode_barrar_so_o_pode_mexer(p):
    _gravar_no_ramo(p, "regras_dos_agentes/exemplo.py", "X = 2\n")
    _gravar_no_ramo(p, "tests/test_exemplo.py", "def test_x(): pass\n")
    assert c17.conferir(p.ctx_comando(eg.ENTREGAR)) == []
