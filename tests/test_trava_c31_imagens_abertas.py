"""Peça 31 (E14; D-1003): na entrega, cada imagem que o ramo gravou na pasta da ordem foi aberta pelo agente; a leitura é
anotada pelo gancho de depois do Read, com o número do agente. Git e gancho de verdade (o projeto de prova)."""

import json

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava import __main__ as trava
from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import agentes
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from tests.trava_ordem_de_exemplo import CAMINHO
from tests.trava_projeto_de_prova import Projeto

PASTA = "relatorios/trabalho-de-prova"
IMAGENS = (f"{PASTA}/antes.png", f"{PASTA}/depois.jpg")


@pytest.fixture
def p(tmp_path):
    """O projeto de prova deste teste."""
    pr = Projeto(tmp_path)
    pr.gravar_ordem(pr.ordem(**{"Pode mexer": f"- `{PASTA}/`"}))           # a 17 não recusa as imagens
    agentes.anotar_abertura(pr.raiz, CAMINHO, "implementador")
    agentes.ligar_nascimento(pr.raiz, "ag-1", "implementador")
    for caminho in IMAGENS + (f"{PASTA}/notas.txt",):
        (pr.copia / caminho).parent.mkdir(parents=True, exist_ok=True)
        (pr.copia / caminho).write_bytes(b"x")
        git.adicionar(pr.copia, caminho)
    git.commit_do_indice(pr.copia, "Item 1 do plano: as imagens")
    return pr


def _ler(p, caminho, agente="ag-1"):
    """A leitura da imagem, pelo gancho de depois do Read."""
    entrada = {"hook_event_name": "PostToolUse", "tool_name": "Read", "agent_id": agente,
               "tool_input": {"file_path": str(p.copia / caminho).replace("/", "\\")}, "tool_response": {}}
    return trava.gancho(json.dumps(entrada), p.raiz)


def test_tem_que_barrar_d1003_entrega_com_imagem_que_o_agente_nao_abriu(p):
    """D-1003 (09/12/2026): "Entrega com uma imagem da pasta que o agente não abriu é recusada" (pelo chamador: a peça
    31 é nova). A imagem aberta por outro agente não conta."""
    assert _ler(p, IMAGENS[0])[0] == 0
    assert _ler(p, IMAGENS[1], agente="outro")[0] == 0
    r = [x for x in chamador.rodar(p.ctx_comando(eg.ENTREGAR)) if "depois.jpg" in x.motivo and "não abriu" in x.motivo]
    assert r, "a entrega passou com uma imagem que o agente não abriu"


def test_nao_pode_barrar_d1003_todas_as_imagens_abertas(p):
    """Não pode barrar: d1003 todas as imagens abertas."""
    from regras_dos_agentes.trava.pecas import c31_imagens_abertas as c31
    for imagem in IMAGENS:
        assert _ler(p, imagem)[0] == 0
    assert c31.conferir(p.ctx_comando(eg.ENTREGAR)) == []
    assert not agentes.anotar_leitura(p.raiz, "ag-1", str(p.copia / PASTA / "notas.txt"))   # só imagem é anotada
