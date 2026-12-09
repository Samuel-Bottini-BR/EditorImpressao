"""Peça 25 (E23; D-996): o Plano da ordem tem os itens numerados, sem número repetido."""

from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from tests.trava_ordem_de_exemplo import CAMINHO, ordem

SIM = "- **Sim do Samuel:** D-968"


def _ctx(plano, tmp_path):
    """O contexto de uma ordem de exemplo, para a peça."""
    return Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(ordem(Plano=plano), CAMINHO))


def test_tem_que_barrar_d996_plano_sem_itens_numerados_ou_repetidos(tmp_path):
    """D-996 (09/12/2026): "Ordem sem itens numerados no Plano é recusada ao abrir" (pelo chamador: a peça 25 é nova)."""
    for plano in (f"- **Completo:** escrever e testar.\n{SIM}", f"- **Completo:**\n  1. a\n  1. b\n{SIM}"):
        r = [x for x in chamador.rodar(_ctx(plano, tmp_path)) if "Plano" in x.motivo and ("numer" in x.motivo
                                                                                         or "repete" in x.motivo)]
        assert r, f"o Plano sem itens numerados (ou repetidos) passou: {plano!r}"


def test_nao_pode_barrar_d996_plano_com_itens_numerados(tmp_path):
    """Não pode barrar: d996 plano com itens numerados."""
    from regras_dos_agentes.trava.pecas import c25_plano_numerado as c25
    assert c25.conferir(_ctx(f"- **Completo:**\n  1. ler\n  2. escrever\n{SIM}", tmp_path)) == []
    assert ordem_lida.ler(ordem(Plano="- **Completo:**\n  1. a\n  10. b\n3. c"), CAMINHO).itens_do_plano() == [1, 10, 3]
