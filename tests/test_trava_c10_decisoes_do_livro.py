"""Peça 10 (E27; D-923): as palavras ao lado de cada número são as da linha do Livro, escritas pelo montar."""

import pytest

from regras_dos_agentes.trava.pecas import c10_decisoes_do_livro as c10
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_tem_que_barrar_numero_fora_do_livro_palavras_trocadas_e_linha_cortada(p):
    p.decisao("D-971", "| D-971 | 08/12/2026 | cortada | x |")
    p.gravar_ordem(p.ordem(Decisões="- D-999\n- D-605: \"palavras inventadas\"\n- D-971: cortada\n- D-957"))
    motivos = " | ".join(r.motivo for r in c10.conferir(p.ctx_abrir()))
    assert "D-999 não está no Livro" in motivos and "não são as da linha" in motivos
    assert "colunas a mais ou a menos" in motivos and "sem as palavras" in motivos


def test_nao_pode_barrar_as_palavras_escritas_pelo_montar(p):
    ctx = p.ctx_abrir()
    linhas = [c10.linha_certa(ctx.livro(), n) for n in ("D-605", "D-957")]
    p.gravar_ordem(p.ordem(Decisões="\n".join(linhas)))
    assert c10.conferir(p.ctx_abrir()) == []
