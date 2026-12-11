"""Peça 8 (E02): o Pode mexer tem um caminho por linha, a partir da pasta do projeto."""

from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from regras_dos_agentes.trava.pecas import c08_pode_mexer_um_por_linha as c08
from tests.trava_ordem_de_exemplo import CAMINHO, ordem


def _ctx(pode, tmp_path):
    return Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(ordem(Pode_mexer=pode), CAMINHO))


def test_tem_que_barrar_dois_numa_linha_disco_e_sair_da_pasta(tmp_path):
    pode = "- `a.py` e `b.py`\n- `D:/programas/x.py`\n- `../fora.py`\nos arquivos da tela"
    assert len(c08.conferir(_ctx(pode, tmp_path))) == 4


def test_nao_pode_barrar_um_caminho_por_linha(tmp_path):
    assert c08.conferir(_ctx("- `regras_dos_agentes/trava/`\n- `novo:tests/test_x.py` — o teste novo", tmp_path)) == []
