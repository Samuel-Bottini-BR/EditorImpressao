"""Peça 6 (E04, E30): conserto com a regra e as cópias (a crítica do plano saiu, D-1000); nunca regra e objetivo juntos."""

from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from regras_dos_agentes.trava.pecas import c06_conserto_completo as c06
from tests.trava_ordem_de_exemplo import CAMINHO, ordem

PLANO_COM_CRITICA = ("- **Completo:** x\n- **Resumo:** y\n- **Crítica do plano:** um conferente novo achou 2 pontos e o "
                     "plano mudou\n- **Sim do Samuel:** D-968")


def _ctx(texto, tmp_path):
    return Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(texto, CAMINHO))


def _conserto(**trocas):
    t = ordem(O_objetivo=None, **trocas)
    return t.replace("## Onde mora", "## A regra do programa\nA miniatura sai branca como o PDF.\n\n## Onde mora")


def test_tem_que_barrar_conserto_sem_copias_sem_critica_e_os_dois_titulos(tmp_path):
    """Tem que barrar: conserto sem copias sem critica e os dois titulos. Licença pelo nome: D-1026."""
    motivos = " | ".join(r.motivo for r in c06.conferir(_ctx(_conserto(), tmp_path)))
    assert "lista das cópias" in motivos                  # a crítica do plano saiu (D-1000)
    juntos = ordem().replace("## Onde mora", "## A regra do programa\nOutra.\n\n## Onde mora")
    assert "um só" in c06.conferir(_ctx(juntos, tmp_path))[0].motivo


def test_nao_pode_barrar_conserto_completo_e_construcao(tmp_path):
    t = _conserto(**{"Todas as cópias conhecidas": "- `core/paginas.py`: sai_branca", "Plano": PLANO_COM_CRITICA})
    assert c06.conferir(_ctx(t, tmp_path)) == []
    assert c06.conferir(_ctx(ordem(), tmp_path)) == []


def test_nao_pode_barrar_d1000_conserto_sem_a_critica_do_plano(tmp_path):
    """D-1000 (09/12/2026, "não vai ter mais conferente de plano"): a ordem de conserto sem a linha "Crítica do plano"
    abre; antes, a peça 6 a recusava."""
    t = _conserto(**{"Todas as cópias conhecidas": "- `core/paginas.py`: sai_branca",
                     "Plano": "- **Completo:** x\n- **Resumo:** y\n- **Sim do Samuel:** D-968"})
    r = c06.conferir(_ctx(t, tmp_path))
    assert r == [], f"o conserto sem a crítica do plano ainda é recusado: {r}"
