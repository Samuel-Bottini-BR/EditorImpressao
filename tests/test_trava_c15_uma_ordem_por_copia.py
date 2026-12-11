"""Peça 15 (furo 3; E20, E22): nenhuma outra ordem trabalhando na mesma cópia; o Fable trabalha sozinho."""

import pytest

from regras_dos_agentes.trava.comum import marcas
from regras_dos_agentes.trava.pecas import c15_uma_ordem_por_copia as c15
from tests.trava_projeto_de_prova import Projeto

OUTRA = "relatorios/outro-trabalho/ORDEM.md"


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def _outra_trabalhando(p, **cabecalho):
    t = marcas.escrever(p.ordem(cabecalho=cabecalho, **{"Pode mexer": "- `docs/`"}), OUTRA, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(t, OUTRA)


def test_tem_que_barrar_segunda_ordem_na_mesma_copia_e_fable_junto(p):
    _outra_trabalhando(p)
    assert any("mesma cópia" in r.motivo for r in c15.conferir(p.ctx_abrir()))
    p.gravar_ordem(p.ordem(cabecalho={"Modelo": "Fable (D-968)", "Cópia de trabalho": "`C:/nao/existe`"}))
    assert any("Fable" in r.motivo for r in c15.conferir(p.ctx_abrir()))


def test_nao_pode_barrar_copia_que_nao_existe_mais_e_ordem_sozinha(p):
    assert c15.conferir(p.ctx_abrir()) == []
    _outra_trabalhando(p, **{"Cópia de trabalho": "`C:/nao/existe/mais`"})
    assert c15.conferir(p.ctx_abrir()) == []


def test_tem_que_barrar_g1_a_outra_aberta_e_ainda_nao_guardada_na_mesma_copia(p):
    """Conferência da trava, G1 (08/12): a outra ordem aberta, com a marca só no arquivo, já ocupa a cópia (D-964)."""
    t = marcas.escrever(p.ordem(**{"Pode mexer": "- `docs/`"}), OUTRA, "Aberta", "08/12/2026 10:00")
    p.gravar_ordem(t, OUTRA, guardar=False)
    assert any("mesma cópia" in r.motivo for r in c15.conferir(p.ctx_abrir()))
