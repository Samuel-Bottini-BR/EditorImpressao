"""De qual ordem é cada agente (peça 22, D-956, D-965): a ligação feita no nascimento, num repositório de verdade."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva
from regras_dos_agentes.trava.comum import agentes


@pytest.fixture
def raiz(tmp_path):
    r = RepositorioDeProva.novo(tmp_path)
    copia = r.raiz / ".." / "outra-copia"
    git.configurar(r.raiz, "user.name", "prova")
    git.configurar(r.raiz, "user.email", "prova@exemplo")
    r.escrever("a.txt", "1\n")
    r.commit("partida")
    r.criar_copia_de_trabalho(copia, "outro")
    r.copia = copia
    return r


def test_nao_pode_barrar_o_agente_ligado_a_ordem_vista_de_qualquer_copia(raiz):
    agentes.anotar_abertura(raiz.raiz, "relatorios/t/ORDEM.md", "implementador")
    assert agentes.esperando_nascer(raiz.copia, "implementador") == "relatorios/t/ORDEM.md"
    assert agentes.ligar_nascimento(raiz.copia, "ag-1", "implementador") == "relatorios/t/ORDEM.md"
    assert agentes.ordem_do_agente(raiz.raiz, "ag-1") == "relatorios/t/ORDEM.md"
    assert agentes.esperando_nascer(raiz.raiz, "implementador") is None


def test_tem_que_barrar_agente_sem_ligacao_e_arquivo_quebrado(raiz):
    assert agentes.ligar_nascimento(raiz.raiz, "ag-2", "verificador") is None
    assert agentes.ordem_do_agente(raiz.raiz, "ag-2") is None
    (git.pasta_comum_do_git(raiz.raiz) / agentes.ARQUIVO).write_text("{ quebrado", encoding="utf-8")
    with pytest.raises(ValueError):
        agentes.ordem_do_agente(raiz.raiz, "ag-1")


def test_tem_que_barrar_m2_a_segunda_abertura_do_mesmo_papel_enquanto_a_primeira_espera(raiz):
    """Conferência da trava, M2 (08/12): duas aberturas do mesmo papel não ficam em dúvida; a segunda é recusada."""
    agentes.anotar_abertura(raiz.raiz, "relatorios/t/ORDEM.md", "implementador")
    with pytest.raises(ValueError):
        agentes.anotar_abertura(raiz.raiz, "relatorios/u/ORDEM.md", "implementador")


def test_nao_pode_barrar_m2_a_espera_do_agente_que_nao_nasceu_vence(raiz):
    """Conferência da trava, M2 (08/12): o agente que não nasceu não prende o papel para sempre (vence em 10 minutos);
    e a abertura desfeita sai da espera."""
    from datetime import datetime, timedelta
    agentes.anotar_abertura(raiz.raiz, "relatorios/t/ORDEM.md", "implementador",
                            quando=datetime.now() - timedelta(minutes=11))
    assert agentes.esperando_nascer(raiz.raiz, "implementador") is None
    agentes.anotar_abertura(raiz.raiz, "relatorios/u/ORDEM.md", "implementador")
    agentes.desfazer_abertura(raiz.raiz, "relatorios/u/ORDEM.md", "implementador")
    assert agentes.esperando_nascer(raiz.raiz, "implementador") is None

