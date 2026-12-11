"""Peça 5 (E30; D-931, D-932): os 16 campos existem e nenhum está vazio."""

from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.pecas import c05_campos_preenchidos as c05
from tests.trava_ordem_de_exemplo import CAMINHO, ordem


def _ctx(texto, tmp_path):
    return Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(texto, CAMINHO))


def test_tem_que_barrar_campo_que_falta_ou_vazio(tmp_path):
    r = c05.conferir(_ctx(ordem(Pode_mexer=None, Dentro="- `x.py`", Entrega="a preencher"), tmp_path))
    motivos = " | ".join(x.motivo for x in r)
    assert "falta o campo \"Pode mexer\"" in motivos and "\"Entrega\" está vazio" in motivos
    assert c05.conferir(_ctx(ordem(**{"Todas as cópias conhecidas": "Não se aplica"}), tmp_path))


def test_nao_pode_barrar_ordem_certa_e_nao_se_aplica_com_motivo(tmp_path):
    assert c05.conferir(_ctx(ordem(), tmp_path)) == []
    t = ordem(**{"Todas as cópias conhecidas": "Não se aplica (não é conserto de raiz)."})
    assert c05.conferir(_ctx(t, tmp_path)) == []


def test_tem_que_barrar_p4_secao_repetida(tmp_path):
    """Conferência da trava, P4 (08/12): a seção repetida não é mais ignorada em silêncio."""
    t = ordem() + "\n## Entrega\nOutra entrega.\n"
    assert any("repetida" in r.motivo for r in c05.conferir(_ctx(t, tmp_path)))

