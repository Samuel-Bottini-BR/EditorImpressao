"""Os caminhos das listas da ordem (E02, E15): um caminho a partir da pasta do projeto; o mesmo arquivo escrito de outro
jeito não escapa de "coberto" nem de "em comum"."""

import pytest

from regras_dos_agentes.trava.comum import caminhos


@pytest.mark.parametrize("texto", [r"D:\programas\x.py", "../fora.py", "./", "*.py", "pasta /x.py", "x.py.",
                                   "a:b.py", " x.py", "/abs.py"])
def test_tem_que_barrar_caminho_fora_da_forma(texto):
    assert caminhos.caminho_da_lista(texto)[2] is not None


@pytest.mark.parametrize("texto,limpo,novo", [(r"regras_dos_agentes\x.py", "regras_dos_agentes/x.py", False),
                                              ("novo:tests/test_x.py", "tests/test_x.py", True),
                                              ("a/./b//c/", "a/b/c/", False)])
def test_nao_pode_barrar_caminho_certo(texto, limpo, novo):
    assert caminhos.caminho_da_lista(texto) == (limpo, novo, None)


def test_tem_que_barrar_o_mesmo_arquivo_com_outro_nome_fica_coberto_e_em_comum():
    assert caminhos.coberto("Regras_dos_Agentes/X.py", ["regras_dos_agentes"])
    assert caminhos.em_comum("core/", "core/filtros.py")
    assert caminhos.em_comum("tests/test_*.py", "tests/")


def test_nao_pode_barrar_arquivos_diferentes():
    assert not caminhos.coberto("core/filtros.py", ["regras_dos_agentes/", "tests/test_x.py"])
    assert not caminhos.em_comum("core/a.py", "core/b.py")
