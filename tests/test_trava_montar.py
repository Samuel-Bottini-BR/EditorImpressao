"""O `montar` (D-923): escreve as palavras das Decisões e a lista dos erros que as peças 10 e 11 conferem."""

import pytest

from regras_dos_agentes.trava.montar import montar
from regras_dos_agentes.trava.pecas import c10_decisoes_do_livro as c10
from regras_dos_agentes.trava.pecas import c11_erros_possiveis as c11
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto


@pytest.fixture
def p(tmp_path):
    return Projeto(tmp_path)


def test_nao_pode_barrar_a_ordem_montada_passa_nas_pecas_10_e_11(p):
    p.gravar_ordem(montar(p.raiz / CAMINHO))
    ctx = p.ctx_abrir()
    assert c10.conferir(ctx) == [] and c11.conferir(ctx) == []


def test_tem_que_barrar_decisao_que_nao_esta_no_livro(p):
    p.gravar_ordem(p.ordem(Decisões="- D-999"))
    with pytest.raises(ValueError):
        montar(p.raiz / CAMINHO)
