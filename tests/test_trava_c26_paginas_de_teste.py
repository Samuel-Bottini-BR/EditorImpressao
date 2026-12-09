"""Peça 26 e o que é "arquivo do programa" (E26, E05; D-997): a ordem que muda o programa lista as páginas de teste."""

import json

import pytest

from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from tests.trava_ordem_de_exemplo import CAMINHO, ordem


@pytest.fixture
def raiz(tmp_path):
    """Uma pasta com o gabarito de prova."""
    (tmp_path / "gabarito").mkdir()
    (tmp_path / "gabarito" / "lista.json").write_text(json.dumps({"paginas": {"palatino_p005": {}}}), encoding="utf-8")
    return tmp_path


def _ctx(raiz, pode_mexer="- `regras_dos_agentes/exemplo.py`", paginas=None):
    """O contexto de uma ordem de exemplo, para a peça."""
    trocas = {"Pode mexer": pode_mexer}
    if paginas is not None:
        trocas["Páginas de teste"] = paginas
    return Contexto(raiz, eg.PODE, ordem=ordem_lida.ler(ordem(**trocas), CAMINHO))


def test_tem_que_barrar_d997_ordem_que_muda_o_programa_sem_paginas_de_teste(raiz):
    """D-997 (09/12/2026): "Ordem que muda o programa sem 'Páginas de teste' recusada" (pelo chamador: a peça 26 é
    nova); também a página que não está no gabarito e a linha que não diz se muda."""
    for paginas in (None, "- horas_p999: não deve mudar", "- palatino_p005"):
        r = [x for x in chamador.rodar(_ctx(raiz, paginas=paginas)) if "Páginas de teste" in x.motivo]
        assert r, f"a ordem que muda o programa passou com as páginas {paginas!r}"


def test_nao_pode_barrar_d997_com_as_paginas_ou_sem_mudar_o_programa(raiz):
    """Não pode barrar: d997 com as paginas ou sem mudar o programa."""
    from regras_dos_agentes.trava.pecas import c26_paginas_de_teste as c26
    assert c26.conferir(_ctx(raiz, paginas="- palatino_p005: não deve mudar")) == []
    assert c26.conferir(_ctx(raiz, pode_mexer="- `relatorios/trabalho-de-prova/`")) == []


@pytest.mark.parametrize("item,muda", [("core/a.py", True), ("tests/test_trava_*.py", True), ("main.py", True),
                                       ("regras_dos_agentes/", True), ("ganchos/pre-commit", True),
                                       ("relatorios/x/", False), ("requirements-dev.txt", False),
                                       (".github/workflows/", False)])
def test_nao_pode_barrar_o_que_e_arquivo_do_programa(item, muda):
    """Não pode barrar: o que e arquivo do programa."""
    from regras_dos_agentes.trava.comum import programa
    assert programa.muda_o_programa([item]) is muda
