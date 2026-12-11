"""Peça 27 (E25; D-1005): a ordem diz o tipo de prova da entrega (print, teste, texto)."""

from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from tests.trava_ordem_de_exemplo import CAMINHO, ordem

CAMPO = "Prova que falha antes e passa depois"


def _ctx(prova, tmp_path):
    """O contexto de uma ordem de exemplo, para a peça."""
    return Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(ordem(**{CAMPO: prova}), CAMINHO))


def test_tem_que_barrar_d1005_prova_sem_o_tipo_ou_com_tipo_que_nao_existe(tmp_path):
    """D-1005 (09/12/2026): "Ordem sem o tipo de prova recusada" (pelo chamador: a peça 27 é nova)."""
    for prova in ("`tests/test_exemplo.py`.", "- **Tipo de prova:** foto\n- `tests/test_exemplo.py`"):
        r = [x for x in chamador.rodar(_ctx(prova, tmp_path)) if "tipo" in x.motivo.lower() and "prova" in x.motivo]
        assert r, f"a prova sem o tipo certo passou: {prova!r}"


def test_nao_pode_barrar_d1005_um_ou_mais_tipos(tmp_path):
    """Não pode barrar: d1005 um ou mais tipos."""
    from regras_dos_agentes.trava.pecas import c27_tipo_de_prova as c27
    for linha in ("- **Tipo de prova:** teste", "- **Tipo de prova:** print | teste", "- **Tipo de prova:** texto e print"):
        assert c27.conferir(_ctx(f"{linha}\n- `tests/test_exemplo.py`", tmp_path)) == [], linha
