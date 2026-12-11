"""A ligação da trava e as ordens que contam (D-938; Tabela 6, "Ordem antiga"): git de verdade."""

import json
import subprocess
import sys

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


def test_reversao_p2_a_ordem_recusada_nao_empresta_o_pode_mexer(tmp_path):
    """Teste de reversão de um conserto anterior à partida desta volta (o P2 da volta 2): falha no código `1354458c`, e
    não entra na falha na partida (D-1007). Conferência da volta 2 da trava, N2 (08/12/2026): o P2 não tinha teste. A ordem que a trava recusou
    (sem a marca "Aberta") não empresta o Pode mexer dela à ordem que continua outra da mesma pasta."""
    from regras_dos_agentes.trava.comum import marcas, ordem_lida
    from tests.trava_ordem_de_exemplo import CAMINHO
    from tests.trava_projeto_de_prova import Projeto
    p = Projeto(tmp_path)
    p.gravar_ordem(marcas.escrever(p.ordem_texto, CAMINHO, "Aberta", "08/12/2026 10:00"))
    recusada = "relatorios/trabalho-de-prova/ORDEM-recusada.md"
    p.gravar_ordem(p.ordem(**{"Pode mexer": "- `core/filtros.py`"}), recusada)
    volta = ordem_lida.ler(p.ordem(Continua_a_ordem=f"`{CAMINHO}`"), "relatorios/trabalho-de-prova/ORDEM-volta.md")
    herdados = oc.pode_mexer_com_herdados(p.raiz, volta, None)
    assert "core/filtros.py" not in herdados, f"a ordem recusada emprestou o Pode mexer: {herdados}"
    assert "regras_dos_agentes/exemplo.py" in herdados                 # a aberta empresta


@pytest.mark.skipif(sys.platform != "win32", reason="a permissão de pasta usada aqui é a do Windows")
def test_tem_que_barrar_n5_pasta_de_relatorios_que_nao_se_abre(repo):
    """Conferência da volta 2 da trava, N5 (08/12/2026): o `os.walk` engolia o erro de leitura, e as ordens de uma pasta
    que não se abre não contavam (a 14 e a 15 passavam sem ver). Agora é "não deu para conferir". Prova de verdade: a
    pasta ganha no Windows a proibição de listar (icacls), tirada no fim."""
    trancada = repo.raiz / "relatorios" / "trancada"
    (trancada / "dentro").mkdir(parents=True)
    (trancada / "dentro" / "ORDEM.md").write_text("x\n", encoding="utf-8")
    subprocess.run(["icacls", str(trancada), "/deny", "*S-1-1-0:(RD)"], check=True, capture_output=True)
    try:
        try:
            pastas, erro = oc.todas_as_pastas_com_ordem(repo.raiz), ""
        except OSError as e:
            pastas, erro = None, str(e)
        assert "não deu para conferir" in erro, f"a pasta que não se abre foi pulada calada: {pastas}"
    finally:
        subprocess.run(["icacls", str(trancada), "/remove:d", "*S-1-1-0"], check=True, capture_output=True)


def test_nao_pode_barrar_sem_a_pasta_relatorios_nao_ha_ordem(tmp_path):
    """Não pode barrar: sem a pasta relatorios nao ha ordem."""
    assert oc.todas_as_pastas_com_ordem(tmp_path) == []
