"""Peça 16 (E10, E27; D-938; caso 1 da lista enxuta): fechada só com o git confirmando; parada só com a decisão do
Samuel e só de ordem aberta pela trava; marca à mão não vale; fechada ou parada não abre agente."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import marcas
from regras_dos_agentes.trava.pecas import c16_estado_da_ordem as c16
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def _parar(p, **extra):
    return p.ctx_comando(eg.FECHAR_OU_PARAR, acao="parar", **extra)


def test_tem_que_barrar_caso1_parar_ordem_que_a_trava_nunca_abriu(p):
    p.decisao("D-971", f"| D-971 | 08/12/2026 | parar a ordem `{CAMINHO}` | x | x | x | x | x | x |")
    r = c16.conferir(_parar(p, data="08/12/2026", numero="D-971"))
    assert any("nunca foi aberta" in x.motivo for x in r)


def test_tem_que_barrar_parar_sem_decisao_e_fechar_sem_o_git_confirmar(p):
    p.gravar_ordem(marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00"))
    assert any("não está no Livro" in x.motivo for x in c16.conferir(_parar(p, data="08/12/2026", numero="D-999")))
    assert any("não dá para fechar" in x.motivo
               for x in c16.conferir(p.ctx_comando(eg.FECHAR_OU_PARAR, acao="fechar")))


def test_tem_que_barrar_ordem_fechada_ou_com_marca_a_mao_nao_abre(p):
    (p.copia / "y.txt").write_text("1\n", encoding="utf-8")
    git.adicionar(p.copia, "y.txt")
    git.commit_do_indice(p.copia, "trabalho")
    ponta = git.commit_completo(p.copia, "HEAD")
    git._rodar_para_escrever(p.raiz, "merge", "-q", "--no-edit", "prova-2026-12-08")
    p.gravar_ordem(marcas.escrever(p.ordem_texto, CAMINHO, "Fechada", "08/12/2026", ponta))
    assert any("está fechada" in x.motivo for x in c16.conferir(p.ctx_abrir()))
    p.gravar_ordem(p.ordem_texto + "\n**Aberta:** 08/12/2026 10:00 — selo 000000000000\n")
    assert any("selo não bate" in x.motivo for x in c16.conferir(p.ctx_abrir()))


def test_nao_pode_barrar_parar_ordem_aberta_com_a_decisao_e_abrir_ordem_aberta(p):
    p.gravar_ordem(marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00"))
    p.decisao("D-971", f"| D-971 | 08/12/2026 | parar a ordem `{CAMINHO}` | x | x | x | x | x | x |")
    assert c16.conferir(_parar(p, data="08/12/2026", numero="D-971")) == []
    assert c16.conferir(p.ctx_abrir()) == []
