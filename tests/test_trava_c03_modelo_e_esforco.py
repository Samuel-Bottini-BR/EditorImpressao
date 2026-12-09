"""Peça 3 (E02; D-897): o modelo e o esforço do pedido são os da ordem; Fable só com a autorização no Livro."""

import pytest

from regras_dos_agentes.trava.pecas import c03_modelo_e_esforco as c03
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_pedido_sem_esforco_diferente_ou_fable_sem_autorizacao(p):
    assert "não diz o modelo e o esforço" in c03.conferir(p.ctx_abrir(esforco=None))[0].motivo
    assert "não é o da ordem" in c03.conferir(p.ctx_abrir(esforco="high"))[0].motivo
    p.gravar_ordem(p.ordem(cabecalho={"Modelo": "Fable"}))
    assert "Fable" in c03.conferir(p.ctx_abrir(modelo="fable"))[0].motivo


def test_nao_pode_barrar_o_modelo_da_ordem_e_fable_autorizado(p):
    assert c03.conferir(p.ctx_abrir(modelo="opus", esforco="medium")) == []
    p.decisao("D-970", f"| D-970 | 08/12/2026 | \"pode usar o Fable\" em `{CAMINHO}` | x | x | x | x | x | x |")
    p.gravar_ordem(p.ordem(cabecalho={"Modelo": "Fable (D-970)"}))
    assert c03.conferir(p.ctx_abrir(modelo="fable", esforco="medium")) == []


def test_tem_que_barrar_d1000_ordem_de_conferencia_sem_esforco_alto(p):
    """D-1000 (09/12/2026): "esforço pode ser alto" para o conferente da entrega. A ordem de conferência (papel de quem
    confere) com esforço médio é recusada."""
    p.gravar_ordem(p.ordem(cabecalho={"Papel do agente": "verificador", "Esforço": "médio"}))
    r = c03.conferir(p.ctx_abrir(papel="verificador", esforco="medium"))
    assert any("esforço alto" in x.motivo for x in r), f"a conferência de esforço médio abriu: {r}"


def test_nao_pode_barrar_d1000_conferencia_de_esforco_alto_e_trabalho_de_esforco_medio(p):
    """Não pode barrar: d1000 conferencia de esforco alto e trabalho de esforco medio."""
    p.gravar_ordem(p.ordem(cabecalho={"Papel do agente": "verificador", "Esforço": "alto"}))
    assert c03.conferir(p.ctx_abrir(papel="verificador", esforco="high")) == []
    p.gravar_ordem(p.ordem())
    assert c03.conferir(p.ctx_abrir(esforco="medium")) == []
