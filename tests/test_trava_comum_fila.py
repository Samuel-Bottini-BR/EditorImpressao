"""A fila de uma linha só e os casos a cobrir 1 a 4 (D-953, D-955), em git e Livro de verdade. C é entregue; V1
continua C e foi parada; R continua V1 ou C; V3 foi recusada pela trava (sem "Aberta")."""

import pytest

from regras_dos_agentes import conversa_com_o_git as git
from regras_dos_agentes.livro import Livro
from regras_dos_agentes.repositorio_de_prova import RepositorioDeProva
from regras_dos_agentes.trava.comum import fila, marcas, ordens_que_contam
from tests.trava_ordem_de_exemplo import ordem

PASTA = "relatorios/t"
DATA = "08/12/2026"


def _caminho(nome):
    return f"{PASTA}/ORDEM-{nome}.md"


class Trabalho:
    """As ordens de uma pasta e o Livro, gravados num repositório de prova no ramo único."""

    def __init__(self, tmp_path):
        self.repo = RepositorioDeProva.novo(tmp_path)
        git.configurar(self.repo.raiz, "user.name", "prova")
        git.configurar(self.repo.raiz, "user.email", "prova@exemplo")
        self.livro = ["# Livro\n"]

    def ordem(self, nome, continua=None, sim=None, aberta=True, entregue=False, parada=None, fechada=False):
        caminho = _caminho(nome)
        trocas = {"Plano": "- **Completo:** x" + (f"\n- **Sim do Samuel:** D-{sim}" if sim else "")}
        if continua:
            trocas["Continua_a_ordem"] = f"`{_caminho(continua)}`"
        t = ordem(**trocas)
        if aberta:
            t = marcas.escrever(t, caminho, "Aberta", DATA + " 10:00")
        if entregue:
            t = marcas.escrever(t, caminho, "Entregue", DATA, "a" * 40)
        if parada:
            t = marcas.escrever(t, caminho, "Parada", DATA, f"D-{parada}")
            self.livro.append(f"| D-{parada} | {DATA} | para a ordem {caminho} | x | x | x | x | x | x |\n")
        if fechada:
            t = marcas.escrever(t, caminho, "Fechada", DATA, "b" * 40)
        self.repo.escrever(caminho, t)

    def fila(self):
        self.repo.escrever("docs/plano/DECISOES.md", "".join(self.livro))
        self.repo.commit("grava")
        git._rodar_para_escrever(self.repo.raiz, "branch", "-M", ordens_que_contam.RAMO_UNICO)
        return fila.ler(self.repo.raiz, PASTA, None, Livro("".join(self.livro)))


@pytest.fixture
def t(tmp_path):
    return Trabalho(tmp_path)


# --- a regra geral ----------------------------------------------------------------------------------------------------

def test_tem_que_barrar_a_segunda_filha_e_o_trabalho_novo_na_pasta_com_fila(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=901, entregue=True)
    f = t.fila()
    assert "já foi continuada" in fila.recusa_da_nova(f, _caminho("N"), _caminho("C"), 902)
    assert "trabalho novo, pasta nova" in fila.recusa_da_nova(f, _caminho("N"), None, 902)


def test_tem_que_barrar_uma_por_vez(t):
    t.ordem("C", sim=900)                            # aberta e ainda trabalhando
    assert "uma por vez" in fila.recusa_da_nova(t.fila(), _caminho("N"), _caminho("C"), 901)


def test_nao_pode_barrar_continuar_a_ultima(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=901, entregue=True)
    f = t.fila()
    assert fila.recusa_da_nova(f, _caminho("N"), _caminho("V1"), 902) is None
    assert fila.ultima(f).caminho == _caminho("V1")


# --- caso 1: a ordem que a trava recusou não entra na fila ------------------------------------------------------------

def test_tem_que_barrar_caso1_continuar_a_ordem_recusada(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=901, parada=905)
    t.ordem("R", continua="V1", sim=906, entregue=True)
    t.ordem("V3", continua="C", sim=907, aberta=False)          # recusada pela trava e gravada
    assert "não está na fila" in fila.recusa_da_nova(t.fila(), _caminho("N"), _caminho("V3"), 908)


def test_nao_pode_barrar_caso1_a_ordem_recusada_nao_faz_V1_parecer_refeita(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=901, parada=905)
    t.ordem("R", continua="V1", sim=906, entregue=True)
    t.ordem("V3", continua="C", sim=907, aberta=False)
    assert fila.recusa_da_nova(t.fila(), _caminho("N"), _caminho("R"), 908) is None


# --- caso 2: a parada registrada depois do "pode" da ordem que refaz -------------------------------------------------

def test_tem_que_barrar_caso2_pode_antes_da_parada(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=901, parada=961)
    assert "registre a parada no Livro antes" in fila.recusa_da_nova(t.fila(), _caminho("R"), _caminho("C"), 960)


def test_nao_pode_barrar_caso2_pode_depois_da_parada_e_V1_sai_da_fila(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=901, parada=961)
    assert fila.recusa_da_nova(t.fila(), _caminho("R"), _caminho("C"), 962) is None


# --- caso 3: os números do Livro comparados como número ---------------------------------------------------------------

def test_tem_que_barrar_caso3_V1_refeita_pela_D1000(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=990, parada=999)
    t.ordem("R", continua="C", sim=1000, entregue=True)
    assert "foi refeita" in fila.recusa_da_nova(t.fila(), _caminho("N"), _caminho("V1"), 1001)


def test_nao_pode_barrar_caso3_continuar_R_parada_pela_D1000(t):
    t.ordem("C", sim=900, entregue=True)
    t.ordem("V1", continua="C", sim=990, parada=997)
    t.ordem("R", continua="C", sim=998, parada=1000)
    assert fila.recusa_da_nova(t.fila(), _caminho("N"), _caminho("R"), 1001) is None


# --- caso 4: o trabalho fechado (a mensagem é da peça 14; aqui, o que a fila diz) --------------------------------------

def test_caso4_trabalho_fechado_e_a_ultima(t):
    t.ordem("C", sim=900, entregue=True, fechada=True)
    t.ordem("V1", continua="C", sim=901, entregue=True, fechada=True)
    f = t.fila()
    assert fila.trabalho_fechado(f) and fila.ultima(f).caminho == _caminho("V1")
    t2 = [o for o in f if o.caminho == _caminho("C")]
    assert not fila.trabalho_fechado(t2 + [fila.NaFila("x", None, True, False, False, None, 1)])


def test_tem_que_barrar_m4_ordem_da_fila_mudada_depois_do_pode(t):
    """Conferência da trava, M4 (08/12): a fila confere a marca do "pode" das outras ordens sempre que as lê (a 21)."""
    t.ordem("C", sim=900, entregue=True)
    caminho = _caminho("C")
    texto = (t.repo.raiz / caminho).read_text(encoding="utf-8")
    com_pode = marcas.escrever(texto, caminho, "Pode", DATA, "D-900")
    t.repo.escrever(caminho, com_pode.replace("Uma ordem de prova, certa em tudo.", "Mudou depois."))
    assert "mudou depois" in fila.recusa_da_nova(t.fila(), _caminho("N"), caminho, 901)

