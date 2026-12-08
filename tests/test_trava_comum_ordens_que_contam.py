"""A ligação da trava e as ordens que contam (D-938; Tabela 6, "Ordem antiga"): git de verdade."""

import json

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva
from regras_dos_agentes.trava.comum import ordens_que_contam as oc

GANCHO = {"hooks": {"PreToolUse": [{"matcher": "Agent|Task", "hooks": [{"type": "command", "command": "x"}]}]}}


@pytest.fixture
def repo(tmp_path):
    r = RepositorioDeProva.novo(tmp_path)
    git.configurar(r.raiz, "user.name", "prova")
    git.configurar(r.raiz, "user.email", "prova@exemplo")
    r.escrever("relatorios/t/ORDEM.md", "antiga\n")
    r.escrever("relatorios/t/ORDEM-mudada.md", "antes\n")
    r.commit("antes da trava")
    git._rodar_para_escrever(r.raiz, "branch", "-m", oc.RAMO_UNICO)
    return r


@pytest.mark.parametrize("matcher,pega", [(None, True), ("", True), ("*", True), ("Agent", True), ("Task, Agent", True),
                                          ("Ag.nt", True), ("Edit|Write", False), ("Agente", False), ("^Task$", False)])
def test_matcher_como_o_claude_code_le(matcher, pega):
    assert oc.matcher_pega(matcher, "Agent") is pega


def test_nao_pode_barrar_sem_ligacao_todas_contam(repo):
    assert oc.commit_da_ligacao(repo.raiz) is None
    assert [o.caminho for o in oc.ordens_da_pasta(repo.raiz, "relatorios/t", None)] == [
        "relatorios/t/ORDEM-mudada.md", "relatorios/t/ORDEM.md"]


def test_tem_que_barrar_a_ordem_antiga_nao_conta_depois_da_ligacao(repo):
    repo.escrever(oc.CONFIGURACAO, json.dumps(GANCHO))
    ligacao = repo.commit("liga a trava")
    repo.escrever(oc.CONFIGURACAO, json.dumps(GANCHO).replace('"x"', '"y"'))   # a linha do gancho muda depois
    repo.escrever("relatorios/t/ORDEM-mudada.md", "depois\n")
    repo.escrever("relatorios/t/ORDEM-nova.md", "nova\n")
    repo.escrever("relatorios/t/notas.md", "não é ordem\n")
    repo.commit("depois")
    assert oc.commit_da_ligacao(repo.raiz) == ligacao
    contam = [o.caminho for o in oc.ordens_da_pasta(repo.raiz, "relatorios/t", ligacao)]
    assert contam == ["relatorios/t/ORDEM-mudada.md", "relatorios/t/ORDEM-nova.md"]
    assert oc.todas_as_pastas_com_ordem(repo.raiz) == ["relatorios/t"]


def test_nao_pode_barrar_configuracao_que_nao_e_json_nao_liga(repo):
    repo.escrever(oc.CONFIGURACAO, "{ quebrado")
    repo.commit("json quebrado")
    assert oc.commit_da_ligacao(repo.raiz) is None
