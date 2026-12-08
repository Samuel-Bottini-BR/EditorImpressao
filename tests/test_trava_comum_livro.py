"""Os números do Livro comparados como número (caso 3 da lista enxuta, P-v6c-2): D-1000 vem depois de D-999."""

import pytest

from regras_dos_agentes import livro


def test_tem_que_barrar_o_que_nao_e_numero_de_decisao():
    for ruim in ("D-12", "1000", "D-1000a", "", "d-1000"):
        with pytest.raises(ValueError):
            livro.numero(ruim)


def test_nao_pode_barrar_numero_maior_que_999():
    assert livro.numero("D-1000") > livro.numero("D-999")
    assert livro.numero(" D-968 ") == 968
    assert sorted(["D-1000", "D-999", "D-990"], key=livro.numero) == ["D-990", "D-999", "D-1000"]
