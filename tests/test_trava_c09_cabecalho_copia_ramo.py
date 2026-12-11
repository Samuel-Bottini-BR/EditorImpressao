"""Peça 9 (E20; D-929, D-930): o Cabeçalho, a cópia no ramo da ordem, a partida na história, nunca o ramo único."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.pecas import c09_cabecalho_copia_ramo as c09
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_ramo_unico_copia_noutro_ramo_e_partida_fora(p):
    p.gravar_ordem(p.ordem(cabecalho={"Ramo": "`obra-2026-10-26`"}))
    assert any("ramo único" in r.motivo for r in c09.conferir(p.ctx_abrir()))
    git._rodar_para_escrever(p.raiz, "branch", "outro-ramo", p.partida)
    p.gravar_ordem(p.ordem(cabecalho={"Ramo": "`outro-ramo`"}))
    assert any("noutro ramo" in r.motivo for r in c09.conferir(p.ctx_abrir()))
    p.gravar_ordem(p.ordem(cabecalho={"Commit de partida": "`" + "f" * 40 + "`"}))
    assert any("não existe" in r.motivo for r in c09.conferir(p.ctx_abrir()))
    p.gravar_ordem(p.ordem(cabecalho={"Tipo de serviço": "conferencia"}))
    assert any("tipo de serviço desconhecido" in r.motivo for r in c09.conferir(p.ctx_abrir()))


def test_tem_que_barrar_partida_fora_do_ramo_unico_sem_continua(p):
    (p.copia / "x.txt").write_text("1\n", encoding="utf-8")
    git.adicionar(p.copia, "x.txt")
    git.commit_do_indice(p.copia, "trabalho no ramo")
    ponta = git.commit_completo(p.copia, "HEAD")
    p.gravar_ordem(p.ordem(cabecalho={"Commit de partida": f"`{ponta[:8]}`"}))
    assert any("não está no ramo único" in r.motivo for r in c09.conferir(p.ctx_abrir()))


def test_nao_pode_barrar_o_cabecalho_certo(p):
    assert c09.conferir(p.ctx_abrir()) == []
