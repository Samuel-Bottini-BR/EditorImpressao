"""Peça 32 (E23; D-996): na entrega, um commit "Item N do plano: ..." para cada número do Plano da ordem."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.trava import chamador
from regras_dos_agentes.trava.comum import entrada_do_gancho as eg
from tests.trava_projeto_de_prova import Projeto

PLANO = "- **Completo:**\n  1. escrever.\n  2. testar.\n- **Resumo:** x\n- **Sim do Samuel:** D-968"


@pytest.fixture
def p(tmp_path):
    """O projeto de prova com a ordem de Plano de dois itens."""
    pr = Projeto(tmp_path)
    pr.gravar_ordem(pr.ordem(Plano=PLANO))
    return pr


def _guardar(p, mensagem, texto):
    """Um commit no ramo da ordem."""
    (p.copia / "regras_dos_agentes" / "exemplo.py").write_text(texto, encoding="utf-8")
    git.adicionar(p.copia, "regras_dos_agentes/exemplo.py")
    git.commit_do_indice(p.copia, mensagem)


def test_tem_que_barrar_d996_item_do_plano_sem_o_seu_commit(p):
    """D-996 (09/12/2026): "Entrega com um item do plano sem o commit 'Item N do plano' é recusada" (pelo chamador: a
    peça 32 é nova)."""
    _guardar(p, "Item 1 do plano: escrever", "X = 2\n")
    _guardar(p, "mais coisa", "X = 3\n")
    r = [x for x in chamador.rodar(p.ctx_comando(eg.ENTREGAR)) if "Item N do plano" in x.motivo and "2" in x.motivo]
    assert r, "a entrega passou sem o commit do item 2"


def test_nao_pode_barrar_d996_um_commit_por_item(p):
    """Cada item com o seu commit passa (outros commits no meio também)."""
    from regras_dos_agentes.trava.pecas import c32_commit_por_item as c32
    _guardar(p, "Item 1 do plano: escrever", "X = 2\n")
    _guardar(p, "um acerto", "X = 3\n")
    _guardar(p, "Item 2 do plano: testar", "X = 4\n")
    assert c32.conferir(p.ctx_comando(eg.ENTREGAR)) == []
