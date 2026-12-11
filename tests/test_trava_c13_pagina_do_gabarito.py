"""Peça 13 (E26; D-890): conserto de imagem cita uma página do gabarito."""

import json

import pytest

from regras_dos_agentes.trava.pecas import c13_pagina_do_gabarito as c13
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    pr = Projeto(tmp_path)
    pr.repo.escrever("core/filtros.py", "# filtros\n")
    pr.repo.escrever("gabarito/lista.json", json.dumps({"paginas": {"palatino_p005": {}}}))
    pr.repo.commit("imagem")
    return pr


def _conserto_de_imagem(p, texto_extra=""):
    t = p.ordem(O_objetivo=None, **{"Pode mexer": "- `core/filtros.py`"})
    return t.replace("## Onde mora", f"## A regra do programa\nO papel sai branco.{texto_extra}\n\n## Onde mora")


def test_tem_que_barrar_conserto_de_imagem_sem_pagina(p):
    p.gravar_ordem(_conserto_de_imagem(p))
    assert "falta o passo antes" in c13.conferir(p.ctx_abrir())[0].o_que_fazer


def test_nao_pode_barrar_conserto_de_imagem_com_pagina_e_construcao(p):
    p.gravar_ordem(_conserto_de_imagem(p, " Página: palatino_p005."))
    assert c13.conferir(p.ctx_abrir()) == []
    p.gravar_ordem(p.ordem())
    assert c13.conferir(p.ctx_abrir()) == []
