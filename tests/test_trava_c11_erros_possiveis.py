"""Peça 11 (E05; D-937): a lista dos erros é a que a tabela dá; o tipo existe e é o da ordem continuada."""

import pytest

from regras_dos_agentes.trava.pecas import c11_erros_possiveis as c11
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_lista_escrita_a_mao_e_tipo_conferencia(p):
    p.gravar_ordem(p.ordem(**{"Erros possíveis deste serviço": "- E02: o que eu achei que cabia"}))
    assert "rode o montar" in c11.conferir(p.ctx_abrir())[0].o_que_fazer
    p.gravar_ordem(p.ordem(cabecalho={"Tipo de serviço": "conferencia"}))
    assert "recusou" in c11.conferir(p.ctx_abrir())[0].motivo


def test_nao_pode_barrar_a_lista_que_a_tabela_da(p):
    ctx = p.ctx_abrir()
    certas = c11.linhas_dos_erros(ctx.ordem.lista("Pode mexer").caminhos, "regras dos agentes", p.copia)
    p.gravar_ordem(p.ordem(**{"Erros possíveis deste serviço": "\n".join(certas)}))
    assert c11.conferir(p.ctx_abrir()) == []
