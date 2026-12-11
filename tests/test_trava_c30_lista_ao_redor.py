"""Peça 30 (E14; D-1015): a ordem de quem confere cita a lista "ao redor" no Guia de leitura, e o arquivo existe."""

from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from regras_dos_agentes.trava.comum import ordem_lida
from regras_dos_agentes.trava.comum.contexto import Contexto
from tests.trava_ordem_de_exemplo import CAMINHO, ordem

LISTA = "relatorios/trabalho-de-prova/ao-redor-1234abcd.txt"
CAB = ("- **Papel do agente:** verificador\n- **Tipo de serviço:** regras dos agentes\n- **Cópia de trabalho:** `D:/x`\n"
       "- **Ramo:** `conf`\n- **Commit de partida:** `1234567`\n- **Modelo:** Opus\n- **Esforço:** alto")


def _ctx(tmp_path, guia, cabecalho=CAB):
    """O contexto de uma ordem de exemplo, para a peça."""
    return Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(ordem(**{"Guia de leitura": guia, "Cabeçalho": cabecalho}),
                                                           CAMINHO))


def test_tem_que_barrar_d1015_conferencia_sem_a_lista_ao_redor_ou_com_lista_que_nao_existe(tmp_path):
    """D-1015 (09/12/2026): "a gerente põe o caminho na ordem do conferente (a trava recusa sem ela)" (pelo chamador: a
    peça 30 é nova)."""
    for guia in ("- `CLAUDE.md`", f"- `CLAUDE.md`\n- **Lista ao redor:** `{LISTA}`"):
        r = [x for x in chamador.rodar(_ctx(tmp_path, guia)) if "ao redor" in x.motivo]
        assert r, f"a ordem de conferência passou com o Guia {guia!r}"


def test_nao_pode_barrar_d1015_com_a_lista_e_a_ordem_de_trabalho(tmp_path):
    """Não pode barrar: d1015 com a lista e a ordem de trabalho."""
    from regras_dos_agentes.trava.pecas import c30_lista_ao_redor as c30
    (tmp_path / LISTA).parent.mkdir(parents=True)
    (tmp_path / LISTA).write_text("x\n", encoding="utf-8")
    assert c30.conferir(_ctx(tmp_path, f"- `CLAUDE.md`\n- **Lista ao redor:** `{LISTA}`")) == []
    assert c30.conferir(Contexto(tmp_path, eg.PODE, ordem=ordem_lida.ler(ordem(), CAMINHO))) == []
