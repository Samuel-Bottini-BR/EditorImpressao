"""O teste do chamador (D-957): ele roda todas as peças da pasta, cada uma no seu momento e pela peça 4; cada peça tem o
seu arquivo de teste com "tem que barrar" e "não pode barrar". Compara o disco (a pasta) com o que o chamador fez (a
anotação da peça 4), nunca duas listas escritas à mão."""

import importlib
from pathlib import Path

import pytest

from regras_dos_agentes.trava import chamador, pecas
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum.contexto import Contexto
from regras_dos_agentes.trava.pecas import c04_quebra_barra as c04

PASTA_DOS_TESTES = Path(__file__).parent


def _modulo(nome):
    return importlib.import_module(f"{pecas.__name__}.{nome}")


@pytest.mark.parametrize("momento", eg.MOMENTOS)
def test_nao_pode_barrar_o_chamador_roda_todas_as_pecas_do_momento(momento, tmp_path):
    c04.rodadas.clear()
    chamador.rodar(Contexto(tmp_path, momento, erros_de_leitura=["prova"]))
    rodadas = sorted(n for m, n in c04.rodadas if m == momento)
    esperadas = sorted(n for n in chamador.nomes_das_pecas() if momento in _modulo(n).MOMENTOS)
    assert rodadas == esperadas


def test_tem_que_barrar_cada_peca_com_numero_momentos_e_o_seu_par_de_testes():
    numeros = []
    for nome in chamador.nomes_das_pecas():
        p = _modulo(nome)
        assert chamador._problema_de_forma(p) is None, nome
        numeros.append(p.NUMERO)
        teste = PASTA_DOS_TESTES / f"test_trava_{nome}.py"
        assert teste.exists(), f"a peça {nome} não tem {teste.name}"
        texto = teste.read_text(encoding="utf-8")
        assert "def test_tem_que_barrar" in texto and "def test_nao_pode_barrar" in texto, teste.name
    assert len(numeros) == len(set(numeros)), "duas peças com o mesmo número"


def test_tem_que_barrar_peca_fora_da_forma_vira_recusa_da_4():
    class SemMomento:
        NUMERO = 30
        MOMENTOS = ("um momento que não existe",)

        @staticmethod
        def conferir(ctx):
            return []
    assert "momentos" in chamador._problema_de_forma(SemMomento)
