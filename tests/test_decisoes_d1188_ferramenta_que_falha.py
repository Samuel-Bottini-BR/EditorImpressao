"""Provas da D-1188 e da D-1193: a ferramenta que não consegue trabalhar numa página (30/12/2026).

AS PALAVRAS DO SAMUEL (docs/plano/DECISOES.md)
  D-1188: "ele devia continuar girando a bolinha até dar certo ou dar um aviso, porque se não o erro vai acontecer e
  ninguem vai ver, simples, vai ser invisivel." · "no caso aquela função que não deu certo né, mas as outras coisas que
  já tinham sido feitas e deram certo continuam aparecendo?" · "acho que um aviso na tela mesmo" · "ele mostra um botão
  para tentar de novo e deveria dizer o porque deu errado né" · na hora do PDF: "2- avisar" · "Sim, pode valer para todas
  as ferramentas".
  D-1193: o aviso fica em cima da página; o filtro inteiro que falha na hora do PDF para o processar, com o "tentar de
  novo"; a folha que falha no Automático fica como estava, e as outras seguem.

O DEFEITO (Lista de bugs, 30/12/2026): a ferramenta que falhava deixava a página sem a mudança, sem aviso nenhum, e a
página errada ia para o disco e para o PDF.

O QUE SE COBRA, com a janela de verdade (escondida) e o PDF de verdade, em cada ferramenta (FERRAMENTAS): a falha que
passa (a bolinha gira, o programa tenta sozinho, a página é a do PDF, sem aviso); a que não passa (o resto da página
aparece, com o aviso em cima dela e no "Para revisar", e nada é guardado); o botão "Tentar de novo"; os caminhos; e o PDF.

PEÇA DE MENTIRA: o erro é posto de propósito onde o programa conversa com a peça de fora (a DLL do ScanTailor respondendo
"faltou memória", o modelo ou a biblioteca levantando MemoryError). A falta de memória de verdade foi provada à parte, num
processo limitado (relatorios/motor-da-previa-parte3-2026-12-23/conserto/memoria_de_verdade.py).

O AVISO É ACHADO PELO NOME DA PEÇA na tela (objectName "avisoDaFerramenta"), e não por uma variável do programa: no código
antigo os testes falham por "nenhum aviso na tela", e não por erro de importação.
Arriscado: pôr o erro mais para dentro (deixaria de ser o que o programa recebe).
"""

from __future__ import annotations

import sys
import threading
import time

import cv2
import numpy as np
import pytest

pytest.importorskip("PySide6")
pytest.importorskip("fitz")

from PySide6.QtCore import QCoreApplication  # noqa: E402

from core import paginas_guardadas as G  # noqa: E402
from core import pipeline as P  # noqa: E402
from core import st_ferramentas as st  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO, TIRAR_FUNDO  # noqa: E402
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401, E402 - fixtures
from tests.test_motor_da_previa import pdf  # noqa: F401, E402 - fixture
from tests.test_motor_da_previa_parte3 import _assentar as _a_tela_para  # noqa: E402
from tests.test_motor_da_previa_parte3 import _diferenca, _esperar, _no_pdf  # noqa: E402

MEMORIA = "Faltou memória no computador. Feche os programas que não estiver usando e tente de novo."
PAROU = "A ferramenta parou no meio e não disse por quê. Tente de novo. Se repetir, avise o Samuel."
NAO_SERVE = "Esta página tem um tamanho que a ferramenta não aceita. Ela sai sem essa mudança."
FALTA_ARQUIVO = "Falta um arquivo do programa. Avise o Samuel."
BOTAO = "Tentar de novo"


# --- o erro de mentira -------------------------------------------------------------------------------------------

class Erro:
    """Um erro posto numa ferramenta: `vezes` conta quantas vezes ela falhou, `chamadas` quantas foi chamada (com ou sem
    erro), e passou() a conserta."""

    def __init__(self, so: int | None = None, codigo: int = st.ERRO_MEMORIA) -> None:
        self.vezes, self.chamadas, self.so, self.codigo = 0, 0, so, codigo

    def falha_agora(self) -> bool:
        self.chamadas += 1
        if self.so is not None and self.vezes >= self.so:
            return False
        self.vezes += 1
        return True

    def passou(self) -> None:
        self.so = 0


def _o_trabalho():
    """O trabalho que está rodando neste fio: a tarefa do programa (um desenho, a medida do livro), que está no pé da pilha, ou
    o próprio fio, no da tela. O fio que uma tarefa abre para ajudá-la (a procura da gravura) conta como dela."""
    fio = threading.current_thread()
    if hasattr(fio, "aberto_por"):
        return fio.aberto_por
    quadro = sys._getframe()
    while quadro.f_back is not None:
        quadro = quadro.f_back
    return quadro.f_locals.get("self", fio)


class ErroEmCadaTrabalho(Erro):
    """As `so` primeiras chamadas falham em CADA trabalho do programa, e não só no primeiro que chegar: quem não tenta de novo
    fica sempre sem a ferramenta, e quem tenta consegue.

    Por que (31/12/2026, rodada 53020552556 do GitHub): com um erro só para todos, a prova da falha que passa às vezes aprovava
    o programa antigo. No "Cortar seguindo o conteúdo" a página 1 é medida por dois trabalhos ao mesmo tempo, o desenho dela e a
    medida do livro: um falhava, e o outro, que não falhava, às vezes deixava a medida certa no lugar.
    Arriscado: contar por fio (o programa reaproveita os fios) ou guardar as tarefas aqui (prenderia as imagens delas)."""

    def __init__(self, so: int, codigo: int = st.ERRO_MEMORIA) -> None:
        super().__init__(so, codigo)
        self._tranca = threading.Lock()                 # dois trabalhos podem falhar juntos

    def falha_agora(self) -> bool:
        trabalho = _o_trabalho()
        with self._tranca:
            self.chamadas += 1
            de_quem, falhas = getattr(trabalho, "erro_de_mentira", (None, 0))
            falhas = falhas if de_quem is self else 0
            if falhas >= self.so:
                return False
            trabalho.erro_de_mentira = (self, falhas + 1)
            self.vezes += 1
            return True


def _dll(monkeypatch, erro: Erro, *nomes: str) -> None:
    """A DLL do ScanTailor responde com o código de erro dela (o de fábrica: 2, "faltou memória")."""
    verdadeira = st.BibliotecaScanTailor.funcao

    def funcao(self, nome):
        achada = verdadeira(self, nome)
        if nome not in nomes or achada is None:
            return achada
        return lambda *a: erro.codigo if erro.falha_agora() else achada(*a)
    monkeypatch.setattr(st.BibliotecaScanTailor, "funcao", funcao)


def _levanta(monkeypatch, erro: Erro, modulo: str, nome: str, de_onde: str | None = None) -> None:
    """A função `nome` levanta MemoryError (só quando chamada por `de_onde`, se vier)."""
    dono = __import__(modulo, fromlist=["x"])
    verdadeira = getattr(dono, nome)

    def nova(*a, **k):
        if (de_onde is None or sys._getframe(1).f_code.co_name == de_onde) and erro.falha_agora():
            raise MemoryError("de mentira")
        return verdadeira(*a, **k)
    monkeypatch.setattr(dono, nome, nova)


def _gravura_dll(monkeypatch, erro: Erro) -> None:
    """A DLL da gravura não consegue; o programa usa o detector antigo (a reserva, D-1187)."""
    from core import gravura_scantailor as gs

    verdadeira = gs.detectar_gravura
    monkeypatch.setattr(gs, "detectar_gravura", lambda *a, **k: (
        gs._indisponivel(gs._MOTIVO_FALTOU_MEMORIA, "de mentira") if erro.falha_agora() else verdadeira(*a, **k)))


def _modelo(monkeypatch, erro: Erro) -> None:
    """O modelo que acha figuras não consegue rodar."""
    from core import detectar_regioes as dr

    sessao = dr._detector._carregar()
    if sessao is None:
        pytest.skip("o modelo de figuras não está nesta cópia")

    class Sessao:
        @staticmethod
        def run(*a, **k):
            if erro.falha_agora():
                raise MemoryError("de mentira")
            return sessao.run(*a, **k)
    monkeypatch.setattr(dr._detector, "_sessao", Sessao())


def _leitor_de_texto(monkeypatch, erro: Erro) -> None:
    """O leitor que acha as linhas do texto não consegue rodar. Sem o arquivo dele (o GitHub não tem `modelos`) não há o
    que falhar: o programa usa o outro jeito de sempre."""
    from core import ocr_doctr

    if not ocr_doctr.CAMINHO_MODELO.exists():
        pytest.skip("o modelo do leitor de texto não está nesta cópia")
    _levanta(monkeypatch, erro, "core.linhas_do_texto", "_detector", "linhas_da_pagina")


def _doxapy(monkeypatch, erro: Erro) -> None:
    import doxapy

    verdadeira = doxapy.Binarization

    class Binarization:
        Algorithms = verdadeira.Algorithms

        def __new__(cls, *a, **k):
            if erro.falha_agora():
                raise MemoryError("de mentira")
            return verdadeira(*a, **k)
    monkeypatch.setattr(doxapy, "Binarization", Binarization)


PB = {"filtro": PRETO_E_BRANCO}
# ferramenta: (campos da página, campos do livro, o nome na tela, quantas chamadas tem a primeira tentativa, quem erra)
FERRAMENTAS = {
    "letras_com_a_cor": ({**PB, "letras_com_a_cor": True}, {}, "Letras com a cor delas", 1,
                         lambda m, e: _dll(m, e, "st_ferramentas_cores")),
    "reduzir_cores": ({"filtro": MELHORAR, "reduzir_cores": True}, {}, "Reduzir cores", 1,
                      lambda m, e: _dll(m, e, "st_ferramentas_cores")),
    "igualar_luz": ({**PB, "luz_igualar": True}, {}, "Igualar a luz", 1,
                    lambda m, e: _dll(m, e, "st_ferramentas_igualar_luz")),
    "chuvisco": ({**PB, "luz_chuvisco": 60}, {}, "Tirar o chuvisco", 1, lambda m, e: _dll(m, e, "st_ferramentas_wiener")),
    "suavizar": ({**PB, "luz_suavizar": True}, {}, "Suavizar as letras", 1,
                 lambda m, e: _dll(m, e, "st_ferramentas_suavizar_cinza", "st_ferramentas_suavizar_preto_e_branco")),
    "pontinhos": ({**PB, "limpar_pontinhos": "st_muito"}, {}, "Limpar a sujeira", 1,
                  lambda m, e: _dll(m, e, "st_ferramentas_pontinhos")),
    "jeito_do_preto": ({**PB, "algoritmo_preto_branco": "st_sauvola"}, {}, "Jeito do preto e branco", 1,
                       lambda m, e: _dll(m, e, "st_ferramentas_preto_e_branco")),
    "desentortar": ({"filtro": MELHORAR, "desentortar": "automatico"}, {}, "Desentortar", 1,
                    lambda m, e: _dll(m, e, "st_ferramentas_desentortar")),
    "endireitar": ({"filtro": MELHORAR}, {"endireitar": True}, "Endireitar", 1,
                   lambda m, e: _dll(m, e, "st_ferramentas_endireitar")),
    "conteudo": ({"filtro": MELHORAR}, {"cortar_bordas": True, "cortar_pelo_conteudo": True}, "Cortar seguindo o conteúdo",
                 1, lambda m, e: _dll(m, e, "st_ferramentas_caixas")),
    "gravura": (PB, {}, "Achar gravuras e fotos", 1, lambda m, e: _levanta(m, e, "core.detectar_regioes", "detectar")),
    # a reserva da gravura já tentava duas vezes sozinha antes desta ordem (21/10/2026)
    "gravura_pela_reserva": (PB, {}, "Achar gravuras e fotos", 2, _gravura_dll),
    "leitor_de_texto": ({**PB, "misto_so_as_letras": True}, {}, "Só as letras", 1, _leitor_de_texto),
    "biblioteca_do_preto": (PB, {}, "Preto e branco", 1, _doxapy),
    "filtro_inteiro": (PB, {}, "Preto e branco", 1, lambda m, e: _levanta(m, e, "core.pipeline", "_filtrar_a_pagina")),
    "tirar_fundo": ({"filtro": TIRAR_FUNDO}, {}, "Tirar o fundo", 1, lambda m, e: _levanta(m, e, "core.camadas", "tirar_fundo")),
    "figuras_no_tirar_fundo": ({"filtro": TIRAR_FUNDO}, {}, "Tirar o fundo", 1,
                               lambda m, e: _levanta(m, e, "core.detectar_regioes", "detectar")),
    "modelo_no_tirar_fundo": ({"filtro": TIRAR_FUNDO}, {}, "Tirar o fundo", 1, _modelo),
}
# precisam de um arquivo de `modelos/`, que nem toda cópia tem (sem ele o caso é pulado): ficam em provas à parte, porque a
# conferência "falha na partida" do GitHub não aceita caso pulado nas test_tem_que_barrar_
COM_MODELO = ("leitor_de_texto", "modelo_no_tirar_fundo")
SEM_MODELO = [f for f in FERRAMENTAS if f not in COM_MODELO]
EM_CAMADAS = ("tirar_fundo", "figuras_no_tirar_fundo", "modelo_no_tirar_fundo")
# uma por arquivo do programa, para as provas mais demoradas
POUCAS = ["letras_com_a_cor", "igualar_luz", "pontinhos", "jeito_do_preto", "desentortar", "endireitar", "conteudo", "gravura",
          "gravura_pela_reserva", "leitor_de_texto", "biblioteca_do_preto", "tirar_fundo", "modelo_no_tirar_fundo"]


@pytest.fixture
def falhar(monkeypatch):
    """falhar(ferramenta, so=None): põe o erro. so=N: só as N primeiras chamadas falham."""
    def por(ferramenta: str, so: int | None = None, codigo: int = st.ERRO_MEMORIA) -> Erro:
        erro = Erro(so, codigo)
        FERRAMENTAS[ferramenta][4](monkeypatch, erro)
        return erro
    return por


@pytest.fixture
def falhar_em_cada_trabalho(monkeypatch):
    """falhar_em_cada_trabalho(ferramenta): o erro da falha que passa (ErroEmCadaTrabalho), nas chamadas da primeira tentativa."""
    comecar = threading.Thread.start

    def start(fio):
        fio.aberto_por = _o_trabalho()
        comecar(fio)

    def por(ferramenta: str) -> Erro:
        monkeypatch.setattr(threading.Thread, "start", start)
        erro = ErroEmCadaTrabalho(FERRAMENTAS[ferramenta][3])
        FERRAMENTAS[ferramenta][4](monkeypatch, erro)
        return erro
    return por


@pytest.fixture
def ligeiro(monkeypatch):
    """Sem a espera entre uma tentativa e outra (se houver)."""
    from core import motor_da_pagina

    monkeypatch.setattr(motor_da_pagina, "ESPERA_ENTRE_TENTATIVAS_S", 0.0, raising=False)


# --- as ajudas ---------------------------------------------------------------------------------------------------

def _assentar(tela) -> None:
    """Nada sendo desenhado, nem o tamanho do livro sendo medido (o "Cortar seguindo o conteúdo" refaz as páginas quando a
    medida do livro inteiro acaba)."""
    def medindo() -> bool:
        return getattr(tela.window(), "medida_do_livro", None) is not None

    while True:
        _esperar(lambda: not medindo(), "a medida do livro")
        _a_tela_para(tela)
        if not medindo():               # o último desenho pode ter mandado medir de novo
            return


def _sem_memorias() -> None:
    """Esquece tudo o que o programa lembra enquanto está aberto: como fechar e abrir de novo."""
    from core import automatico, linhas_do_texto

    for memoria in (P._GEOMETRIAS, P._CONTEUDOS, P._TAMANHOS, P._DECISOES_DO_FUNDO, P._DESENTORTADAS, P._DPIS_DO_SCAN,
                    P._ANGULOS_MEDIDOS, P._TAMANHOS_PRONTOS, automatico._MEDIDAS_GUARDADAS):
        memoria.clear()
    linhas_do_texto.esquecer()


def _abrir(janela, pdf: str, tmp_path, ferramenta: str | None = None):  # noqa: F811
    """O livro aberto do zero na página 1. O "Tirar o fundo" precisa de um PDF em camadas."""
    livro = tmp_path / "livro.pdf"
    if ferramenta in EM_CAMADAS:
        from tests.test_tirar_fundo_no_programa import _pdf_camadas

        _pdf_camadas(tmp_path, "livro.pdf", paginas=2)
    elif not livro.exists():
        livro.write_bytes(open(pdf, "rb").read())
    janela.abrir_livro(str(livro))
    if janela.aviso_do_fundo is not None:
        janela.aviso_do_fundo.done(0)
    janela.show()
    janela.move(-3000, -3000)
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas is not None and tela.previas.ja_pronta(0, tela._dpi_atual) is not None, "a página 1")
    _assentar(tela)
    return tela


def _por(tela, ferramenta: str, indices=(0,)) -> None:
    """Liga a ferramenta (na página 1, ou no livro), como o clique dela faria, sem esperar o desenho."""
    da_pagina, do_livro = FERRAMENTAS[ferramenta][:2]
    if ferramenta in ("letras_com_a_cor", "suavizar"):
        # estas duas dão uns pontos diferentes no desenho que ACHA a gravura e nos seguintes, com ela já achada (sem falha
        # nenhuma, e já antes desta ordem: Lista de bugs, 31/12/2026). Aqui a gravura já está achada quando a pessoa clica
        tela._registrar("ajuste_filtro", "pagina", list(indices), dict(PB), "prova")
        _assentar(tela)
    _sem_memorias()
    for campo, valor in do_livro.items():
        setattr(tela.projeto, campo, valor)
    tela._registrar("ajuste_filtro", "pagina", list(indices), dict(da_pagina), "prova")
    if do_livro.get("cortar_pelo_conteudo"):
        tela.window()._comecar_a_medir_o_livro()      # como o programa faz ao ligar esta opção


def _avisos() -> list[tuple[str, str, object]]:
    """Os avisos de ferramenta à vista agora, em qualquer janela do programa: (título, motivo, botão)."""
    from PySide6.QtWidgets import QApplication, QFrame, QLabel, QPushButton

    achados = []
    for janela_ in QApplication.topLevelWidgets():
        for peca in janela_.findChildren(QFrame, "avisoDaFerramenta"):
            if peca.isVisible():
                achados.append((peca.findChild(QLabel, "tituloDoAviso").text(), peca.findChild(QLabel, "motivoDoAviso").text(),
                                peca.findChild(QPushButton)))
    return achados


def _o_aviso(nome: str, pagina: int = 1, motivo: str = MEMORIA):
    """O único aviso na tela, conferido: a ferramenta com o nome da tela, o número da página, o motivo e o botão."""
    avisos = _avisos()
    assert avisos, "nenhum aviso na tela"
    assert len(avisos) == 1, f"mais de um aviso na tela: {[a[:2] for a in avisos]}"
    titulo, porque, botao = avisos[0]
    assert nome in titulo and f"página {pagina}" in titulo, f"o aviso não diz a ferramenta e a página: {titulo!r}"
    assert porque == motivo, porque
    assert botao is not None and botao.text() == BOTAO and botao.isEnabled()
    return botao


def _para_revisar(projeto) -> list[tuple[int, str]]:
    """(página, texto) das linhas de falha do "Para revisar" (a lista do painel, da janela grande e do "Antes de
    processar")."""
    from core import avisos

    return [(a.indice + 1, a.titulo) for a in avisos.pendentes_do_livro(projeto) if a.codigo.startswith("falhou:")]


def _nada_guardado(tela, indice: int = 0) -> None:
    """A página com erro não está no disco (as duas guardas dela teriam a marca do estado de agora)."""
    assert G.esperar_gravacoes(60)
    impressao = P.impressao_da_pagina(tela.projeto, tela.projeto.paginas[indice], P.o_tamanho_do_livro_de_agora(tela.projeto))
    pasta_ = tela.previas.pasta_do_disco
    assert pasta_ is not None
    assert G.ler(pasta_, impressao) is None, "a página feita com erro foi guardada no disco"


def _a_grande(tela) -> np.ndarray:
    return tela.previas.ja_pronta(tela.indice_pagina, tela._dpi_atual)


def _e_a_do_pdf(tela, tmp_path, monkeypatch, nome: str) -> None:
    da_tela = _a_grande(tela)
    _sem_memorias()
    erro = _diferenca(nome, da_tela, _no_pdf(tela, tmp_path, monkeypatch)[tela.indice_pagina])
    assert erro is None, erro


# --- a falha que passa -------------------------------------------------------------------------------------------

@pytest.mark.parametrize("ferramenta", [f for f in SEM_MODELO if f != "biblioteca_do_preto"])
def test_tem_que_barrar_a_falha_que_passa_e_tentada_de_novo_sozinha(janela, pdf, tmp_path, monkeypatch,  # noqa: F811
                                                                   falhar_em_cada_trabalho, ligeiro, ferramenta):
    """O mesmo de _a_falha_que_passa, em cada ferramenta que não precisa de `modelos/`."""
    _a_falha_que_passa(janela, pdf, tmp_path, monkeypatch, falhar_em_cada_trabalho, ferramenta)


# a biblioteca do preto que falha uma vez só já era chamada de novo antes desta ordem: não prova o conserto
@pytest.mark.parametrize("ferramenta", [*COM_MODELO, "biblioteca_do_preto"])
def test_d1188_a_falha_que_passa_com_o_modelo(janela, pdf, tmp_path, monkeypatch, falhar_em_cada_trabalho,  # noqa: F811
                                              ligeiro, ferramenta):
    _a_falha_que_passa(janela, pdf, tmp_path, monkeypatch, falhar_em_cada_trabalho, ferramenta)


def _a_falha_que_passa(janela, pdf, tmp_path, monkeypatch, falhar_em_cada_trabalho, ferramenta) -> None:  # noqa: F811
    """Um erro só na primeira tentativa, de quem quer que chame a ferramenta (ErroEmCadaTrabalho): a bolinha gira, o programa
    tenta de novo sozinho, a página é a do PDF, e não há aviso nenhum. Falha no código antigo, em qualquer ordem dos
    desenhos: a página ficava sem a ferramenta."""
    tela = _abrir(janela, pdf, tmp_path, ferramenta)
    erro = falhar_em_cada_trabalho(ferramenta)
    girou = []
    _por(tela, ferramenta)
    antes = _a_grande(tela)

    def chegou():
        if erro.vezes and _a_grande(tela) is antes:
            tela._acertar_as_bolinhas()
            girou.append(tela.bolinha_da_pagina.carregando)
        return erro.vezes and tela.previas.ja_pronta(0, tela._dpi_atual) is not None and not tela.previas.medida_pendente(0)
    _esperar(chegou, "a página com a ferramenta")
    _assentar(tela)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    assert erro.chamadas > erro.vezes, "a ferramenta falhou e não foi tentada de novo"
    assert all(girou), "a bolinha parou antes de a página ficar pronta"
    assert not _avisos(), f"apareceu um aviso de uma falha que passou: {[a[:2] for a in _avisos()]}"
    assert not _para_revisar(tela.projeto)
    erro.passou()                       # o PDF com que se compara é o certo
    _e_a_do_pdf(tela, tmp_path, monkeypatch, f"página 1 ({FERRAMENTAS[ferramenta][2]}, a primeira tentativa falhou)")


# --- a falha que não passa, e o botão -------------------------------------------------------------------------------

@pytest.mark.parametrize("ferramenta", SEM_MODELO)
def test_tem_que_barrar_a_falha_que_nao_passa_avisa_e_o_botao_conserta(janela, pdf, tmp_path, monkeypatch, falhar,  # noqa: F811
                                                                     ligeiro, ferramenta):
    """O mesmo de _a_falha_que_nao_passa, em cada ferramenta que não precisa de `modelos/`."""
    _a_falha_que_nao_passa(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta)


@pytest.mark.parametrize("ferramenta", COM_MODELO)
def test_d1188_a_falha_que_nao_passa_com_o_modelo(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro, ferramenta):  # noqa: F811
    _a_falha_que_nao_passa(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta)


def _a_falha_que_nao_passa(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta) -> None:  # noqa: F811
    """Erro em todas as tentativas: a página aparece com o resto, com o aviso em cima dela (a ferramenta, a página, o
    motivo e o botão) e no "Para revisar"; a bolinha para; nada é guardado. Sem o erro, um clique no "Tentar de novo"
    refaz a página, igual à do PDF, e o aviso sai dos dois lugares. Falha no código antigo: nenhum aviso na tela."""
    nome = FERRAMENTAS[ferramenta][2]
    tela = _abrir(janela, pdf, tmp_path, ferramenta)
    erro = falhar(ferramenta)
    _por(tela, ferramenta)
    _assentar(tela)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    assert _a_grande(tela) is not None, "a página sumiu"
    botao = _o_aviso(nome)
    tela._acertar_as_bolinhas()
    assert not tela.bolinha_da_pagina.carregando, "a bolinha continua girando com o aviso na tela"
    revisar = [linha for linha in _para_revisar(tela.projeto) if linha[0] == 1]
    assert any(nome in linha[1] for linha in revisar), f"a página 1 não está no Para revisar: {revisar}"
    _nada_guardado(tela)

    # clicar com o erro ainda lá: tenta de novo e o aviso continua
    vezes = erro.vezes
    botao.click()
    _assentar(tela)
    assert erro.vezes > vezes, "o botão não tentou de novo"
    botao = _o_aviso(nome)

    erro.passou()
    botao.click()
    _assentar(tela)
    assert not _avisos(), f"o aviso ficou depois de dar certo: {[a[:2] for a in _avisos()]}"
    assert not [linha for linha in _para_revisar(tela.projeto) if linha[0] == 1]
    _e_a_do_pdf(tela, tmp_path, monkeypatch, f"página 1 ({nome}, depois do Tentar de novo)")


# --- os motivos ---------------------------------------------------------------------------------------------------

DA_DLL = [f for f in FERRAMENTAS if f in ("letras_com_a_cor", "reduzir_cores", "igualar_luz", "chuvisco", "suavizar", "pontinhos",
                                          "jeito_do_preto", "desentortar", "endireitar", "conteudo")]


def _desenhar(projeto) -> np.ndarray:
    from core.pdf_io import abrir_pdf

    doc = abrir_pdf(projeto.caminho_entrada)
    try:
        return P.renderizar_pagina(doc, projeto, projeto.paginas[0], dpi=projeto.qualidade_dpi)[0]
    finally:
        doc.close()


def _projeto_com(pdf: str, ferramenta: str):  # noqa: F811
    from tests.test_motor_da_previa import _projeto

    da_pagina, do_livro = FERRAMENTAS[ferramenta][:2]
    projeto = _projeto(pdf)
    projeto.endireitar = projeto.cortar_bordas = False
    for coisa, campos in ((projeto, do_livro), (projeto.paginas[0], da_pagina)):
        for campo, valor in campos.items():
            setattr(coisa, campo, valor)
    _sem_memorias()
    return projeto


def _frases_do_aviso(projeto) -> list[str]:
    from core import analise

    return [analise.descrever(c).frase for c in projeto.paginas[0].alertas if c.startswith("falhou:")]


@pytest.mark.parametrize("ferramenta", DA_DLL)
@pytest.mark.parametrize("codigo, frase, tentativas", [
    (st.ERRO_MEMORIA, MEMORIA, 3), (st.ERRO_INTERNO, PAROU, 3)], ids=["faltou memória", "parou no meio"])
def test_d1188_cada_ferramenta_diz_o_motivo_certo(pdf, falhar, ligeiro, ferramenta, codigo, frase, tentativas):  # noqa: F811
    """O código que a DLL devolve vira a frase certa, a mesma em toda ferramenta, e a ferramenta é tentada três vezes.
    Falha no código antigo: nenhum motivo chegava à página."""
    projeto = _projeto_com(pdf, ferramenta)
    erro = falhar(ferramenta, codigo=codigo)
    _desenhar(projeto)
    assert _frases_do_aviso(projeto) == [frase]
    por_tentativa = 1 if ferramenta != "suavizar" else 2          # o suavizar chama a DLL duas vezes por desenho
    assert erro.vezes == tentativas * por_tentativa, f"tentou {erro.vezes} vezes"


@pytest.mark.parametrize("ferramenta", DA_DLL)
def test_d1188_a_pagina_que_nao_serve_vai_direto_ao_aviso(pdf, monkeypatch, ligeiro, ferramenta):  # noqa: F811
    """Página grande demais para a ferramenta: repetir não adianta, o aviso vem na primeira vez, com a frase dela."""
    projeto = _projeto_com(pdf, ferramenta)
    monkeypatch.setattr(st, "PONTOS_MAXIMOS", 1000)
    desenhos = []
    monkeypatch.setattr(P, "_preparar_a_pagina", lambda *a, _v=P._preparar_a_pagina, **k: desenhos.append(1) or _v(*a, **k))
    _desenhar(projeto)
    assert _frases_do_aviso(projeto) == [NAO_SERVE]
    assert len(desenhos) == 1, f"desenhou {len(desenhos)} vezes uma página que nunca vai servir"


@pytest.mark.parametrize("ferramenta", DA_DLL)
def test_d1188_falta_arquivo_vai_direto_ao_aviso_e_o_botao_procura_de_novo(pdf, tmp_path, monkeypatch, ligeiro,  # noqa: F811
                                                                          ferramenta):
    """Sem o arquivo da ferramenta: o aviso vem na primeira vez. Se o arquivo aparece, a tentativa seguinte já o usa, sem
    fechar o programa. Falha no código antigo: a biblioteca que não abria uma vez só era procurada de novo ao reabrir o
    programa."""
    projeto = _projeto_com(pdf, ferramenta)
    # a primeira vez acha a gravura e a deixa na página; o desenho seguinte, com ela já achada, tem uns pontos diferentes em
    # duas ferramentas (ver _por). A comparação é com a gravura já achada
    _desenhar(projeto)
    _sem_memorias()
    certa = _desenhar(projeto)
    _sem_memorias()
    sumida = st.BibliotecaScanTailor(tmp_path / "nao_existe.dll")
    monkeypatch.setattr(st, "_padrao", sumida)
    _desenhar(projeto)
    assert _frases_do_aviso(projeto) == [FALTA_ARQUIVO]
    sumida.caminho = st.CAMINHO_DLL.resolve()             # o arquivo voltou
    assert np.array_equal(_desenhar(projeto), certa)
    assert _frases_do_aviso(projeto) == []


@pytest.mark.parametrize("texto", ["bad allocation", "OpenCV(5.0.0) (-4:Insufficient memory) Failed to allocate 46657824 bytes"])
def test_d1188_a_falta_de_memoria_do_opencv_e_reconhecida(texto):
    """Os dois textos com que o OpenCV avisou a falta de memória de verdade (conserto/espera_ajuda.txt, 31/12/2026). O primeiro
    virava "A ferramenta parou no meio e não disse por quê"."""
    from core import motor_da_pagina as M

    assert M.MOTIVOS[M.qual_motivo(cv2.error(texto))][0] == MEMORIA


def test_d1188_o_erro_que_nao_passa_nao_segura_as_imagens_na_memoria(pdf, tmp_path, monkeypatch):  # noqa: F811
    """O filtro falha nas três tentativas. Quando a página é preparada mais uma vez, para aparecer sem ele, as três de antes já
    saíram da memória; e no fim só fica a que a tela recebeu. Sem a limpeza do Python ajudando (ela vem quando quer, e a falta
    de memória não a chama). Defeito achado em 31/12/2026: o erro guardava as páginas de todas as tentativas."""
    import gc
    import weakref

    from core.pdf_io import abrir_pdf

    projeto = _projeto_com(pdf, "filtro_inteiro")
    vivas, na_ultima = [], []
    preparar = P._preparar_a_pagina

    def preparar_e_anotar(*a, **k):
        na_ultima[:] = [i for i, r in enumerate(vivas) if r() is not None]
        feita = preparar(*a, **k)
        feita.imagem = feita.imagem.copy()           # nesta página ela é a própria folha aberta, a mesma nas quatro vezes
        vivas.append(weakref.ref(feita.imagem))
        return feita

    def falhar_(*_a, **_k):
        raise MemoryError("de mentira")
    monkeypatch.setattr(P, "_preparar_a_pagina", preparar_e_anotar)
    monkeypatch.setattr(P, "_filtrar_a_preparada", falhar_)
    doc = abrir_pdf(projeto.caminho_entrada)
    gc.collect()
    gc.disable()
    try:
        img, _mono = P.renderizar_pagina(doc, projeto, projeto.paginas[0], dpi=projeto.qualidade_dpi)
        assert len(vivas) == 4 and img is not None
        assert not na_ultima, f"na hora de fazer a página sem o filtro, ainda estavam na memória as das tentativas {na_ultima}"
        assert [i for i, r in enumerate(vivas) if r() is not None] in ([], [3])
        with_erro = []
        try:                                             # no PDF o erro sobe: depois de tratado, nada fica
            P._desenhar_a_pagina(projeto, doc, projeto.folhas[0], projeto.paginas[0], projeto.qualidade_dpi)
        except P.FiltroNaoFuncionou as erro:
            with_erro.append(str(erro))
        assert with_erro
        assert not [i for i, r in enumerate(vivas[4:]) if r() is not None], "o erro do PDF segurou as páginas"
    finally:
        gc.enable()
        doc.close()


def test_d1188_a_falha_no_erros_log_diz_o_que_foi(pdf, falhar, ligeiro, monkeypatch):  # noqa: F811
    """O "Cortar seguindo o conteúdo" falhava sem deixar rastro nenhum, nem no erros.log (Lista de bugs, 30/12)."""
    import registro
    from core import motor_da_pagina

    # cada falha vai para o erros.log uma vez por sessão, e outro teste pode já ter falhado igual
    monkeypatch.setattr(motor_da_pagina, "_FALHAS_NO_LOG", set(), raising=False)
    linhas = []
    monkeypatch.setattr(registro, "registrar_erro", lambda origem, detalhe: linhas.append(f"{origem}: {detalhe}"))
    projeto = _projeto_com(pdf, "conteudo")
    falhar("conteudo")
    _desenhar(projeto)
    assert any("Cortar seguindo o conteúdo" in linha for linha in linhas), linhas


# --- os caminhos --------------------------------------------------------------------------------------------------

def _com_a_falha(janela, pdf, tmp_path, falhar, ferramenta="letras_com_a_cor", indices=(0,)):  # noqa: F811
    tela = _abrir(janela, pdf, tmp_path, ferramenta)
    erro = falhar(ferramenta)
    _por(tela, ferramenta, indices)
    _assentar(tela)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    return tela, erro


COR = "Letras com a cor delas"


def test_tem_que_barrar_duas_lado_a_lado_mostra_o_aviso_da_pagina_que_falhou(janela, pdf, tmp_path, falhar, ligeiro):  # noqa: F811
    """"Duas lado a lado": com a falha na página 1 e depois também na 2, cada uma tem o aviso dela, com o número certo, e
    o botão de cada um conserta a página dele."""
    from ui.tela_conferir import DUAS

    tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    tela.definir_mostrar(DUAS)
    _assentar(tela)
    _o_aviso(COR, 1)
    tela.ir_para_pagina(2)
    _por(tela, "letras_com_a_cor", (1, 2))
    _assentar(tela)
    titulos = [a[0] for a in _avisos()]
    assert len(titulos) == 2 and any("página 2" in t for t in titulos) and any("página 3" in t for t in titulos), titulos
    erro.passou()
    next(a[2] for a in _avisos() if "página 2" in a[0]).click()
    _assentar(tela)
    assert ["página 3" in a[0] for a in _avisos()] == [True], [a[0] for a in _avisos()]


def test_tem_que_barrar_o_aplicar_em_varias_paginas(janela, pdf, tmp_path, falhar, ligeiro):  # noqa: F811
    """A ferramenta usada nas três páginas, falhando em todas: cada uma vai para o "Para revisar", e cada uma mostra o aviso
    dela quando se chega nela. Falha no código antigo: nada avisava."""
    tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar, indices=(0, 1, 2))
    for indice in range(3):
        tela.ir_para_pagina(indice)
        _assentar(tela)
        _o_aviso(COR, indice + 1)
    assert [linha[0] for linha in _para_revisar(tela.projeto)] == [1, 2, 3]
    erro.passou()
    _o_aviso(COR, 3).click()
    _assentar(tela)
    assert not _avisos()
    assert 3 not in [linha[0] for linha in _para_revisar(tela.projeto)]


def test_tem_que_barrar_voltar_a_pagina_tenta_de_novo(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro):  # noqa: F811
    """Ir para outra página tira o aviso da tela (ele é da página 1); ao voltar, a memória já tem lugar e a página sai
    certa sozinha."""
    tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    _o_aviso(COR)
    tela.ir_para_pagina(2)
    _assentar(tela)
    assert not _avisos(), "o aviso da página 1 ficou na página 3"
    erro.passou()
    tela.ir_para_pagina(0)
    _assentar(tela)
    assert not _avisos() and not _para_revisar(tela.projeto)
    _e_a_do_pdf(tela, tmp_path, monkeypatch, "página 1, voltando a ela")


def test_tem_que_barrar_trocar_o_filtro_e_voltar(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro):  # noqa: F811
    """Outro filtro não usa a ferramenta: o aviso sai. Voltar ao de antes tenta de novo: com o erro, o aviso volta; sem
    ele, a página sai certa."""
    tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    _o_aviso(COR)
    tela._escolher_filtro(MAGICO_PRO)
    _assentar(tela)
    assert not _avisos() and not _para_revisar(tela.projeto), "o Mágico pro não usa a ferramenta que falhou"
    tela._escolher_filtro(PRETO_E_BRANCO)
    _assentar(tela)
    _o_aviso(COR)
    tela._escolher_filtro(MAGICO_PRO)
    _assentar(tela)
    erro.passou()
    tela._escolher_filtro(PRETO_E_BRANCO)
    _assentar(tela)
    assert not _avisos() and not _para_revisar(tela.projeto)
    _e_a_do_pdf(tela, tmp_path, monkeypatch, "página 1, trocando o filtro e voltando")


def test_tem_que_barrar_desfazer_e_refazer(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro):  # noqa: F811
    """Desfazer a ferramenta tira o aviso; refazer tenta de novo."""
    tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    _o_aviso(COR)
    tela.desfazer()
    _assentar(tela)
    assert not _avisos() and not _para_revisar(tela.projeto), "a ferramenta foi desfeita e o aviso ficou"
    tela.refazer()
    _assentar(tela)
    _o_aviso(COR)
    tela.desfazer()
    _assentar(tela)
    erro.passou()
    tela.refazer()
    _assentar(tela)
    assert not _avisos() and not _para_revisar(tela.projeto)
    _e_a_do_pdf(tela, tmp_path, monkeypatch, "página 1, desfazendo e refazendo")


def test_tem_que_barrar_fechar_e_reabrir_com_o_erro_ainda_la(janela, pdf, tmp_path, falhar, ligeiro):  # noqa: F811
    """O livro reaberto com o erro ainda acontecendo: o aviso aparece de novo, com a página certa."""
    tela, _erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    janela._salvar_agora()
    _sem_memorias()
    janela.abrir_livro(str(tmp_path / "livro.pdf"))
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas.ja_pronta(0, tela._dpi_atual) is not None, "a página 1 depois de reabrir")
    _assentar(tela)
    _o_aviso(COR)
    assert [linha[0] for linha in _para_revisar(tela.projeto)] == [1]


@pytest.mark.parametrize("qual", ["tela cheia dos filtros", "tela cheia, com uma opção mexida nela", "Ver de perto",
                                  "Ver de perto, comparando"])
def test_tem_que_barrar_as_outras_janelas_com_a_pagina_grande(janela, pdf, tmp_path, falhar, ligeiro, qual):  # noqa: F811
    """A tela cheia dos filtros e o "Ver de perto" mostram o mesmo aviso, em cima da página deles, e o botão de lá conserta.
    Falha no código antigo: a página sem a ferramenta, sem aviso."""
    from ui.tela_ampliada import TelaAmpliada
    from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia

    if qual == "tela cheia, com uma opção mexida nela":
        tela = _abrir(janela, pdf, tmp_path)
        _sem_memorias()
        erro = falhar("letras_com_a_cor")
    else:
        tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    if qual.startswith("tela cheia"):
        outra = FiltrosEmTelaCheia(tela, parent=janela)
    else:
        outra = TelaAmpliada(tela, parent=janela)
    outra.show()
    outra.move(-3000, -3000)
    if qual == "tela cheia, com uma opção mexida nela":
        outra.escolher(PRETO_E_BRANCO)
        outra._guardar_opcao("letras_com_a_cor", True)
    if qual == "Ver de perto, comparando":
        outra.botao_comparar.setChecked(True)
        outra._alternar_comparar()
    try:
        _esperar(lambda: _avisos_de(outra), f"o aviso na janela ({qual})", 90)
        _assentar(tela)
        avisos = _avisos_de(outra)
        assert len(avisos) == 1, [a[:2] for a in avisos]
        titulo, motivo, botao = avisos[0]
        assert COR in titulo and "página 1" in titulo and motivo == MEMORIA and botao.text() == BOTAO
        erro.passou()
        botao.click()
        _esperar(lambda: not _avisos_de(outra), "o aviso sair da janela", 90)
    finally:
        outra.close()
    _assentar(tela)
    assert not _avisos() and not _para_revisar(tela.projeto)


def _avisos_de(peca) -> list[tuple[str, str, object]]:
    from PySide6.QtWidgets import QFrame, QLabel, QPushButton

    return [(p.findChild(QLabel, "tituloDoAviso").text(), p.findChild(QLabel, "motivoDoAviso").text(), p.findChild(QPushButton))
            for p in peca.findChildren(QFrame, "avisoDaFerramenta") if p.isVisible()]


def test_d1188_nas_miniaturas_nao_aparece_aviso(janela, pdf, tmp_path, falhar, ligeiro):  # noqa: F811
    """A ordem: "Nas miniaturas não aparece aviso". A grade "Todas as páginas" aberta não mostra nenhum, e as figurinhas
    aparecem."""
    tela, _erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    tela.miniaturas.botao_ver_todas.click()
    _assentar(tela)
    assert not _avisos()
    assert all(q.pixmaps[0] is not None for q in tela.todas.quadros)


def test_tem_que_barrar_a_figurinha_e_refeita_quando_a_ferramenta_da_certo(janela, pdf, tmp_path, monkeypatch, falhar,  # noqa: F811
                                                                         ligeiro):
    """A figurinha feita com o erro não fica para sempre: quando a página dá certo, ela é a do PDF."""
    from tests.test_motor_da_previa_parte3 import _da_tira

    tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    erro.passou()
    _o_aviso(COR).click()
    _assentar(tela)
    da_tira = _da_tira(tela, 0)
    _sem_memorias()
    erro_ = _diferenca("tira, página 1, depois do Tentar de novo", da_tira, _no_pdf(tela, tmp_path, monkeypatch)[0])
    assert erro_ is None, erro_


# --- uma falha, um aviso ---------------------------------------------------------------------------------------------

def test_d1188_a_falha_da_gravura_nao_da_dois_avisos(janela, pdf, tmp_path, falhar, ligeiro, monkeypatch):  # noqa: F811
    """A gravura já tinha uma caixa, uma vez por sessão ("Gravuras e fotos"). Com o aviso novo na página, a pessoa não vê
    as duas coisas pela mesma falha."""
    caixas = []
    monkeypatch.setattr(type(janela), "avisar", lambda _s, mensagem, titulo="Um momento": caixas.append((titulo, mensagem)))
    _com_a_falha(janela, pdf, tmp_path, falhar, "gravura_pela_reserva")
    _o_aviso("Achar gravuras e fotos")
    assert not caixas, caixas


def test_d1187_a_marcacao_da_reserva_nao_fica_no_projeto(janela, pdf, tmp_path, falhar, ligeiro):  # noqa: F811
    """O detector antigo continua de reserva na página da tela, mas o que ele achou não fica no livro: a tentativa seguinte
    procura de novo. Falha no código antigo: a marcação dele ficava gravada como a boa."""
    tela, _erro = _com_a_falha(janela, pdf, tmp_path, falhar, "gravura_pela_reserva")
    assert not tela.projeto.paginas[0].selecao, "a marcação achada pela reserva ficou no projeto"
    assert not tela.projeto.paginas[0].gravura_feita_com


# --- o PDF -----------------------------------------------------------------------------------------------------------

def _responder(monkeypatch, titulo: str, escolha: str, vistas: list) -> None:
    """Clica `escolha` na caixa de título `titulo` e anota o texto e as linhas dela."""
    from PySide6.QtCore import QTimer
    from PySide6.QtWidgets import QDialog, QPushButton

    from PySide6.QtWidgets import QMessageBox

    for classe in (QDialog, QMessageBox):
        de_antes = classe.exec

        def _exec(caixa, _de_antes=de_antes):
            if caixa.windowTitle() == titulo:
                def clicar():
                    vistas.append((caixa.linhas() if hasattr(caixa, "linhas") else caixa.text(),
                                   [b.text() for b in caixa.findChildren(QPushButton)]))
                    next(b for b in caixa.findChildren(QPushButton) if b.text() == escolha).click()
                QTimer.singleShot(0, clicar)
            return _de_antes(caixa)
        monkeypatch.setattr(classe, "exec", _exec)


def _fazer_o_pdf(janela, tmp_path, monkeypatch, fim: tuple) -> None:
    """O "Confirmar e processar", com o destino já escolhido, até uma das telas de `fim`."""
    import ui.janela_confirmar as confirmar

    monkeypatch.setattr(confirmar, "pedir_confirmacao", lambda *_a, **_k: tmp_path / "saida" / "pronto.pdf")
    (tmp_path / "saida").mkdir(exist_ok=True)
    janela.tela_conferir._pedir_processamento()
    fim_s = time.monotonic() + 240
    while time.monotonic() < fim_s:
        QCoreApplication.processEvents()
        if janela.telas.currentIndex() in fim and janela.tarefa is not None and not janela.tarefa.isRunning():
            for _ in range(20):
                QCoreApplication.processEvents()
            return
        time.sleep(0.01)
    raise AssertionError("o processar não terminou")


def _frases_da_tela_final(janela) -> str:
    from PySide6.QtWidgets import QLabel

    return "\n".join(r.text() for r in janela.tela_final.findChildren(QLabel) if r.isVisible())


def test_tem_que_barrar_antes_de_processar_lista_a_falha_e_ver_leva_a_pagina(janela, pdf, tmp_path, monkeypatch,  # noqa: F811
                                                                           falhar, ligeiro):
    """"Antes de processar" lista a página, a ferramenta e o motivo; "ver" leva a ela e não processa. Falha no código
    antigo: a janela nem abria."""
    tela, _erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    tela.ir_para_pagina(2)
    _assentar(tela)
    vistas: list = []
    _responder(monkeypatch, "Antes de processar", "ver", vistas)
    processou = []
    tela.processar.connect(lambda: processou.append(1))
    monkeypatch.setattr(janela, "processar", lambda: None)
    try:
        tela.processar.disconnect(janela.processar)
    except (RuntimeError, TypeError):
        pass
    tela._pedir_processamento()
    assert vistas, "a janela Antes de processar não apareceu"
    linha = next((x for x in vistas[0][0] if COR in x), None)
    assert linha is not None and "Página 1" in linha and MEMORIA in linha, vistas[0][0]
    assert {"ver", "continuar assim mesmo"} <= set(vistas[0][1])
    assert not processou and tela.indice_pagina == 0


def test_tem_que_barrar_no_pdf_a_ferramenta_e_tentada_de_novo_e_o_aviso_some(janela, pdf, tmp_path, monkeypatch,  # noqa: F811
                                                                          falhar, ligeiro):
    """"continuar assim mesmo", e na hora do PDF a memória já voltou: a página sai certa, o aviso some do livro e o "Ficou
    pronto!" não fala de problema."""
    from ui.janela_principal import FINAL

    tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    vistas: list = []
    _responder(monkeypatch, "Antes de processar", "continuar assim mesmo", vistas)
    erro.passou()
    _fazer_o_pdf(janela, tmp_path, monkeypatch, (FINAL,))
    assert vistas, "a janela Antes de processar não apareceu"
    assert COR not in _frases_da_tela_final(janela)
    assert not _para_revisar(tela.projeto), "o PDF saiu certo e o aviso ficou no livro"


def test_tem_que_barrar_o_ficou_pronto_diz_que_pagina_saiu_sem_que_ferramenta(janela, pdf, tmp_path, monkeypatch,  # noqa: F811
                                                                           falhar, ligeiro):
    """A ferramenta falha também na hora do PDF: ele é feito, e o "Ficou pronto!" diz a página e a ferramenta. Falha no código
    antigo: "Ficou pronto!", e mais nada."""
    from ui.janela_principal import FINAL

    _tela, _erro = _com_a_falha(janela, pdf, tmp_path, falhar, indices=(0, 2))
    _responder(monkeypatch, "Antes de processar", "continuar assim mesmo", [])
    _fazer_o_pdf(janela, tmp_path, monkeypatch, (FINAL,))
    texto = _frases_da_tela_final(janela)
    assert COR in texto and "páginas 1 e 3" in texto, texto


def test_tem_que_barrar_d1193_o_filtro_inteiro_que_falha_para_o_pdf(janela, pdf, tmp_path, monkeypatch, falhar,  # noqa: F811
                                                                  ligeiro):
    """D-1193: o próprio filtro que não consegue, na hora do PDF, depois das tentativas, PARA o processar: a caixa diz a
    página e o motivo e tem o "tentar de novo", que faz o PDF. Falha no código antigo: não dizia a página, e só tentava uma
    vez."""
    from ui.janela_principal import FINAL

    tela = _abrir(janela, pdf, tmp_path)
    tela._registrar("ajuste_filtro", "pagina", [1], {"filtro": PRETO_E_BRANCO}, "prova")
    _assentar(tela)
    for pagina in tela.projeto.paginas:
        pagina.alertas = []
    erro = falhar("filtro_inteiro")
    de_verdade = P._filtrar_a_pagina
    monkeypatch.setattr(P, "_filtrar_a_pagina", lambda pr, pg, *a, **k: (
        de_verdade(pr, pg, *a, **k) if pg.folha == 1 else _sem_erro(erro, de_verdade, pr, pg, *a, **k)))
    vistas: list = []
    quantas = []

    def _exec_da_caixa(caixa):
        vistas.append((caixa.text(), [b.text() for b in caixa.buttons()]))
        quantas.append(erro.vezes)
        erro.passou()                                      # a pessoa fechou os outros programas
        next(b for b in caixa.buttons() if b.text() == "tentar de novo").click()
    from PySide6.QtCore import QTimer
    from PySide6.QtWidgets import QMessageBox

    de_antes = QMessageBox.exec
    monkeypatch.setattr(QMessageBox, "exec", lambda c: (QTimer.singleShot(0, lambda: _exec_da_caixa(c)), de_antes(c))[1])
    _fazer_o_pdf(janela, tmp_path, monkeypatch, (FINAL,))
    assert vistas, "o processar não parou"
    texto, botoes = vistas[0]
    assert "Preto e branco" in texto and "página 2" in texto and MEMORIA in texto, texto
    assert botoes == ["tentar de novo", "entendi"]
    assert quantas[0] == 3, f"o filtro foi tentado {quantas[0]} vezes"
    assert (tmp_path / "saida" / "pronto.pdf").is_file()


def _sem_erro(erro: Erro, funcao, *a, **k):
    """Chama `funcao` com o erro de mentira desligado só para esta chamada."""
    so, erro.so = erro.so, 0
    try:
        return funcao(*a, **k)
    finally:
        erro.so = so


# --- o Automático e o livro todo ----------------------------------------------------------------------------------

def _livro_de_duplas(caminho, folhas: int = 3) -> str:
    """Folhas deitadas com duas páginas cada (para o Dividir), a 300 DPI."""
    import fitz

    from tests.test_motor_da_previa import _folha

    doc = fitz.open()
    for n in range(folhas):
        img = np.hstack([_folha(2 * n)[:, 30:], _folha(2 * n + 1)[:, 30:]])
        ok, png = cv2.imencode(".png", img)
        assert ok
        pagina = doc.new_page(width=img.shape[1] * 72 / 300, height=img.shape[0] * 72 / 300)
        pagina.insert_image(pagina.rect, stream=png.tobytes())
    doc.save(str(caminho))
    doc.close()
    return str(caminho)


def _rodar(janela, etapas: list, **opcoes) -> None:
    from core import automatico as A

    caiu = None
    try:
        janela.rodar_o_automatico(pedido=A.Pedido(etapas, opcoes), esperar=True, perguntar=False)
    except MemoryError as erro:
        caiu = erro
    assert caiu is None, "a falha de uma folha derrubou o Automático inteiro"
    _assentar(janela.tela_conferir)


def _o_automatico_acabar(janela) -> None:
    """O Automático posto a rodar pelo botão acabou, e a tela de conferir voltou sem aviso."""
    from ui.janela_principal import CONFERIR

    _esperar(lambda: janela.telas.currentIndex() == CONFERIR, "o Automático acabar")
    _esperar(lambda: not _avisos(), "o aviso sair")


def _folhas_com_falha(projeto) -> dict[int, list[str]]:
    from core import analise

    return {f.indice: [analise.descrever(c).titulo for c in f.alertas if c.startswith("falhou:")]
            for f in projeto.folhas if any(c.startswith("falhou:") for c in f.alertas)}


def test_tem_que_barrar_o_dividir_que_falha_no_automatico_avisa(janela, tmp_path, monkeypatch, ligeiro):  # noqa: F811
    """O Dividir sem memória em todas as folhas: a conta do programa divide no lugar (a reserva, como hoje) e cada folha
    ganha o aviso. Falha no código antigo: nada, nem no erros.log."""
    from core import automatico as A

    janela.abrir_livro(_livro_de_duplas(tmp_path / "duplas.pdf"))
    janela.show()
    _assentar(janela.tela_conferir)
    erro = Erro()
    _dll(monkeypatch, erro, "st_ferramentas_dividir")
    _rodar(janela, [A.DIVIDIR], dividir_folhas=True, dividir_como="scantailor")
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    projeto = janela.tela_conferir.projeto
    assert all(f.dividir for f in projeto.folhas), "a reserva deixou de dividir"
    falhas = _folhas_com_falha(projeto)
    assert sorted(falhas) == [0, 1, 2] and all("Dividir" in t[0] for t in falhas.values()), falhas
    _o_aviso("Dividir", 1)


def test_tem_que_barrar_o_dividir_que_falha_uma_vez_divide_no_lugar_certo(janela, tmp_path, monkeypatch, ligeiro):  # noqa: F811
    """O Dividir falha só na primeira tentativa: as folhas saem divididas onde o ScanTailor divide, sem aviso."""
    from core import automatico as A

    livro = _livro_de_duplas(tmp_path / "duplas.pdf")
    janela.abrir_livro(livro)
    janela.show()
    _assentar(janela.tela_conferir)
    opcoes = dict(dividir_folhas=True, dividir_como="scantailor")
    erro = Erro(so=1)
    _dll(monkeypatch, erro, "st_ferramentas_dividir")
    _rodar(janela, [A.DIVIDIR], **opcoes)
    assert erro.vezes == 1
    projeto = janela.tela_conferir.projeto
    onde = [round(f.posicao_corte, 5) for f in projeto.folhas]
    assert not _folhas_com_falha(projeto)
    _sem_memorias()
    janela.tela_conferir.desfazer()
    _rodar(janela, [A.DIVIDIR], **opcoes)
    assert onde == [round(f.posicao_corte, 5) for f in janela.tela_conferir.projeto.folhas]


def test_tem_que_barrar_d1193_uma_folha_que_falha_nao_derruba_o_automatico(janela, pdf, tmp_path, monkeypatch, ligeiro):  # noqa: F811
    """D-1193: a segunda folha não abre (faltou memória). Só ela fica como estava, com o aviso; as outras saem prontas.
    Falha no código antigo: o Automático inteiro não fazia nada, e a caixa não dizia a folha."""
    import core.pdf_io as pdf_io
    from core import automatico as A

    tela = _abrir(janela, pdf, tmp_path)
    era = [(p.filtro, p.recorte) for p in tela.projeto.paginas][1]
    verdadeira = pdf_io.pagina_para_array
    erro = Erro()

    def abre(doc, indice, *a, **k):
        if indice == 1 and erro.falha_agora():
            raise MemoryError("de mentira")
        return verdadeira(doc, indice, *a, **k)
    monkeypatch.setattr(pdf_io, "pagina_para_array", abre)
    caixas = []
    monkeypatch.setattr(type(janela), "avisar", lambda _s, m, titulo="Um momento": caixas.append(m))
    _sem_memorias()
    _rodar(janela, [A.ENDIREITAR, A.CORTAR, A.LIMPAR], endireitar=True, cortar_bordas=True, filtro_padrao=MELHORAR)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    projeto = janela.tela_conferir.projeto
    assert [projeto.paginas[i].filtro for i in (0, 2)] == [MELHORAR, MELHORAR], f"as outras folhas não foram feitas: {caixas}"
    assert (projeto.paginas[1].filtro, projeto.paginas[1].recorte) == era, "a folha que falhou mudou"
    assert 1 in _folhas_com_falha(projeto) or 2 in [linha[0] for linha in _para_revisar(projeto)]
    # e, sem o erro, rodar de novo faz a que faltou e tira o aviso
    erro.passou()
    _rodar(janela, [A.ENDIREITAR, A.CORTAR, A.LIMPAR], endireitar=True, cortar_bordas=True, filtro_padrao=MELHORAR)
    projeto = janela.tela_conferir.projeto
    assert projeto.paginas[1].filtro == MELHORAR
    assert not _folhas_com_falha(projeto) and not _para_revisar(projeto)


def test_tem_que_barrar_o_tentar_de_novo_da_folha_dividida_pelo_automatico(janela, tmp_path, monkeypatch, ligeiro):  # noqa: F811
    """O Dividir falhou no Automático nas três folhas. Sem o erro, um clique no "Tentar de novo" da primeira põe o corte dela
    onde o ScanTailor corta e tira o aviso dela; as outras duas continuam como estavam, com o aviso. Falha no código antigo:
    nem aviso, nem botão."""
    from core import automatico as A

    janela.abrir_livro(_livro_de_duplas(tmp_path / "duplas.pdf"))
    janela.show()
    tela = janela.tela_conferir
    _assentar(tela)
    opcoes = dict(dividir_folhas=True, dividir_como="scantailor")
    _rodar(janela, [A.DIVIDIR], **opcoes)
    certo = [f.posicao_corte for f in tela.projeto.folhas]
    tela.desfazer()
    _sem_memorias()
    erro = Erro()
    _dll(monkeypatch, erro, "st_ferramentas_dividir")
    _rodar(janela, [A.DIVIDIR], **opcoes)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    da_reserva = [f.posicao_corte for f in tela.projeto.folhas]
    tela.ir_para_pagina(0)
    _assentar(tela)
    erro.passou()
    _o_aviso("Dividir", 1).click()
    _o_automatico_acabar(janela)
    _assentar(tela)
    agora = [f.posicao_corte for f in tela.projeto.folhas]
    assert agora == [certo[0], *da_reserva[1:]], (agora, certo, da_reserva)
    assert sorted(_folhas_com_falha(tela.projeto)) == [1, 2]


def test_tem_que_barrar_o_tentar_de_novo_da_folha_que_nao_abriu_no_automatico(janela, pdf, tmp_path, monkeypatch,  # noqa: F811
                                                                             ligeiro):
    """D-1193: a segunda folha não abriu no Automático. Sem o erro, o "Tentar de novo" roda nela o que o Automático tinha
    pedido, e o aviso sai; as outras duas não mudam."""
    import core.pdf_io as pdf_io
    from core import automatico as A

    tela = _abrir(janela, pdf, tmp_path)
    verdadeira = pdf_io.pagina_para_array
    erro = Erro()

    def abre(doc, indice, *a, **k):
        if indice == 1 and erro.falha_agora():
            raise MemoryError("de mentira")
        return verdadeira(doc, indice, *a, **k)
    monkeypatch.setattr(pdf_io, "pagina_para_array", abre)
    _sem_memorias()
    _rodar(janela, [A.ENDIREITAR, A.CORTAR, A.LIMPAR], endireitar=True, cortar_bordas=True, filtro_padrao=MELHORAR)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    outras = [repr(tela.projeto.paginas[i]) for i in (0, 2)]
    erro.passou()
    tela.ir_para_pagina(1)
    _assentar(tela)
    _o_aviso("Automático", 2).click()
    _o_automatico_acabar(janela)
    _assentar(tela)
    um, dois = tela.projeto.paginas[:2]
    assert (dois.filtro, dois.automatico) == (um.filtro, um.automatico) and dois.filtro == MELHORAR
    assert [repr(tela.projeto.paginas[i]) for i in (0, 2)] == outras, "as outras páginas mudaram"
    assert not _folhas_com_falha(tela.projeto) and not _para_revisar(tela.projeto)


def test_tem_que_barrar_o_dividir_a_mao_com_o_motor_falhando(janela, tmp_path, monkeypatch, ligeiro):  # noqa: F811
    """A ferramenta Dividir com o motor de corte sem memória. Na folha inteira a linha azul é a da reserva, e o aviso diz isso
    em cima da página. "dividir esta" corta nela e o aviso fica na folha ("Para revisar"). Sem o erro, o "Tentar de novo" leva
    o corte para onde o motor corta, e o aviso sai. O Desfazer volta o corte e o aviso juntos. Falha no código antigo: o corte
    da reserva passava pelo do motor."""
    tela, erro, certo = _dividida_a_mao_com_a_falha(janela, tmp_path, monkeypatch)
    da_reserva = tela.projeto.folhas[0].posicao_corte
    erro.passou()
    _o_aviso("Dividir", 1).click()
    _esperar(lambda: not _avisos(), "o aviso sair da folha")
    _assentar(tela)
    assert tela.projeto.folhas[0].posicao_corte == pytest.approx(certo, abs=1e-3), (certo, da_reserva)
    assert not _para_revisar(tela.projeto)
    tela.desfazer()
    _assentar(tela)
    assert tela.projeto.folhas[0].posicao_corte == da_reserva and _para_revisar(tela.projeto), "o Desfazer não voltou os dois"


def _dividida_a_mao_com_a_falha(janela, tmp_path, monkeypatch) -> tuple:  # noqa: F811
    """A folha 1 dividida à mão ("dividir esta") na linha da reserva, com o motor de corte sem memória e o aviso à vista.
    Devolve (tela, erro, onde o motor corta)."""
    from core import automatico as A

    janela.abrir_livro(_livro_de_duplas(tmp_path / "duplas.pdf", 2))
    janela.show()
    tela = janela.tela_conferir
    _assentar(tela)
    _rodar(janela, [A.DIVIDIR], dividir_folhas=True, dividir_como="scantailor")
    certo = tela.projeto.folhas[0].posicao_corte
    tela.desfazer()
    _sem_memorias()
    erro = Erro()
    _dll(monkeypatch, erro, "st_ferramentas_dividir")

    def lida():
        _esperar(lambda: tela._chave_lendo is None and tela._linha_do_motor(tela.indice_folha) is not None, "a linha do motor")
        _assentar(tela)
    tela.escolher_ferramenta("dividir")
    tela._ir_para(0)
    lida()
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    _o_aviso("Dividir", 1)
    assert not _para_revisar(tela.projeto), "nada mudou no livro ainda"
    tela._dividir_esta()
    _assentar(tela)
    assert tela.projeto.folhas[0].dividir
    _o_aviso("Dividir", 1)
    assert _para_revisar(tela.projeto), "a folha cortada na linha da reserva não está no Para revisar"
    return tela, erro, certo


def test_d1193_a_faixa_de_baixo_nao_repete_o_aviso(janela, pdf, tmp_path, falhar, ligeiro):  # noqa: F811
    """O aviso da ferramenta fica só em cima da página; a faixa de baixo continua com os outros avisos dela."""
    tela, _erro = _com_a_falha(janela, pdf, tmp_path, falhar)
    _o_aviso(COR)
    assert COR not in tela.texto_faixa.text() and MEMORIA not in tela.texto_faixa.text(), tela.texto_faixa.text()


def test_tem_que_barrar_o_depois_do_automatico_mostra_o_aviso(janela, pdf, tmp_path, falhar, ligeiro):  # noqa: F811
    """O "depois" da janela do Automático com uma ferramenta falhando: o mesmo aviso em cima da página dele."""
    from core import automatico as A

    tela = _abrir(janela, pdf, tmp_path)
    erro = falhar("filtro_inteiro")
    _sem_memorias()
    guia = janela.abrir_o_automatico()
    guia.radios_de_filtro[PRETO_E_BRANCO].click()
    item = guia.lista.item_da_etapa(A.LIMPAR)
    from PySide6.QtCore import Qt

    if item.checkState() != Qt.Checked:
        item.setCheckState(Qt.Checked)
    try:
        # o "depois" de antes do clique no filtro (o Original) também avisa: espera o do Preto e branco
        _esperar(lambda: erro.vezes and any("Preto e branco" in a[0] for a in _avisos_de(guia)),
                 "o aviso no depois do Automático", 120)
        titulo, motivo, botao = _avisos_de(guia)[0]
        assert "página 1" in titulo and motivo == MEMORIA
        erro.passou()
        botao.click()
        _esperar(lambda: not _avisos_de(guia), "o aviso sair do depois do Automático", 120)
    finally:
        janela._fechar_a_janela_do_automatico()
    _assentar(tela)


# --- a fila da falta de memória (31/12/2026) -----------------------------------------------------------------------
#
# Achado de 31/12/2026: com várias páginas juntas e o computador no limite, todas tentavam de novo ao mesmo tempo, ficavam sem
# memória outra vez, e em 3 de 23 rodadas de verdade o Windows fechou o programa sem aviso (conserto/cai_ou_nao.txt, na pasta
# relatorios/motor-da-previa-parte3-2026-12-23). A 2a e a 3a tentativas passaram a esperar a vez, uma página de cada vez. Estas
# provas são da fila (core/motor_da_pagina.tentar), com erros de mentira; o que ela adianta de verdade está medido lá.

def _na_fila() -> int:
    """Quantos fios estão agora esperando a vez."""
    quantos = 0
    for quadro in sys._current_frames().values():
        while quadro is not None:
            if quadro.f_code.co_name == "esperar" and quadro.f_code.co_filename.endswith("motor_da_pagina.py"):
                quantos += 1
                break
            quadro = quadro.f_back
    return quantos


class _outra_pagina_na_vez:
    """`with _outra_pagina_na_vez() as outra: ...`: outra página, a que também faltou memória, está com a vez e demora.
    outra.acabar() a termina."""

    def __enter__(self):
        import threading

        from core import motor_da_pagina as M

        self._acabe, com_a_vez, vezes = threading.Event(), threading.Event(), []

        def fazer():
            vezes.append(1)
            if len(vezes) == 1:
                raise MemoryError("de mentira")
            com_a_vez.set()
            self._acabe.wait(120)
        self._fio = threading.Thread(target=lambda: M.tentar(fazer), daemon=True)
        self._fio.start()
        assert com_a_vez.wait(20)
        return self

    def acabar(self) -> None:
        self._acabe.set()
        self._fio.join(20)

    def __exit__(self, *_erro) -> bool:
        self.acabar()
        return False


class _EmOutroFio:
    """fazer() num fio, com o erro ou o resultado guardado."""

    def __init__(self, fazer) -> None:
        import threading

        self.resultado = self.erro = None

        def correr():
            try:
                self.resultado = fazer()
            except BaseException as erro:  # noqa: BLE001 - quem prova confere qual foi
                self.erro = erro.with_traceback(None)
        self.fio = threading.Thread(target=correr, daemon=True)
        self.fio.start()

    def acabar(self, segundos: float) -> None:
        self.fio.join(segundos)
        assert not self.fio.is_alive(), f"não acabou em {segundos} s"


def _so_as_repeticoes(monkeypatch, juntar: int = 1) -> list[int]:
    """A lista que cresce com quantas páginas estavam sendo tentadas DE NOVO juntas, a cada nova tentativa. `juntar`: as
    primeiras tentativas de `juntar` páginas acabam juntas (para as repetições se encontrarem, se puderem)."""
    import threading

    from core import motor_da_pagina as M

    verdadeira, tranca, juntas, agora = M.tentar, threading.Lock(), [], []
    encontro = threading.Barrier(juntar)

    def tentar(fazer, *a, **k):
        if M.dentro_de_uma_tentativa():
            return verdadeira(fazer, *a, **k)
        vezes = []

        def contada():
            vezes.append(1)
            if len(vezes) == 1:
                try:
                    return fazer()
                finally:
                    try:
                        encontro.wait(30)
                    except threading.BrokenBarrierError:
                        pass
            with tranca:
                agora.append(1)
                juntas.append(len(agora))
            try:
                time.sleep(0.05)
                return fazer()
            finally:
                with tranca:
                    agora.pop()
        return verdadeira(contada, *a, **k)
    monkeypatch.setattr(M, "tentar", tentar)
    return juntas


@pytest.mark.parametrize("ferramenta", list(FERRAMENTAS))
def test_d1188_na_falta_de_memoria_uma_pagina_de_cada_vez(pdf, tmp_path, monkeypatch, falhar, ferramenta):  # noqa: F811
    """Duas páginas sendo feitas juntas e a mesma ferramenta sem memória nas duas: as novas tentativas nunca andam juntas. Vale
    para todas as ferramentas, porque só `tentar` repete. Falha no código de antes da fila (694e4b76): 2 juntas."""
    from core.pdf_io import abrir_pdf

    livro = pdf
    if ferramenta in EM_CAMADAS:
        from tests.test_tirar_fundo_no_programa import _pdf_camadas

        _pdf_camadas(tmp_path, "livro.pdf", paginas=2)
        livro = str(tmp_path / "livro.pdf")
    projetos = [_projeto_com(livro, ferramenta) for _ in range(2)]
    for projeto in projetos:
        projeto.tem_camadas = ferramenta in EM_CAMADAS
    erro = falhar(ferramenta)
    juntas = _so_as_repeticoes(monkeypatch, juntar=2)

    def desenhar(projeto):
        doc = abrir_pdf(projeto.caminho_entrada)
        try:
            P.renderizar_pagina(doc, projeto, projeto.paginas[0], dpi=projeto.qualidade_dpi)
        finally:
            doc.close()
    fios = [_EmOutroFio(lambda p=p: desenhar(p)) for p in projetos]
    for fio in fios:
        fio.acabar(170)
        assert fio.erro is None or isinstance(fio.erro, P.FiltroNaoFuncionou), repr(fio.erro)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    assert len(juntas) == 4 and max(juntas) == 1, f"tentando de novo juntas: {juntas}"


def test_d1188_a_fila_mora_num_lugar_so():
    """Só core/motor_da_pagina.tentar repete e espera: nenhuma ferramenta tem a sua própria fila ou conta de tentativas."""
    from pathlib import Path

    raiz = Path(P.__file__).resolve().parents[1]
    donos = {arquivo.name for onde in ("core", "ui") for arquivo in (raiz / onde).rglob("*.py")
             if any(nome in arquivo.read_text(encoding="utf-8") for nome in ("_FILA_DA_MEMORIA", "ESPERA_NA_FILA_S", "TENTATIVAS + 1"))}
    assert donos == {"motor_da_pagina.py"}


def test_d1188_o_fio_da_tela_nunca_espera_na_fila():
    """Com outra página na vez, a conta feita no fio da tela tenta as três vezes na hora, como antes."""
    from core import motor_da_pagina as M

    vezes = []

    def fazer():
        vezes.append(1)
        raise MemoryError("de mentira")
    with _outra_pagina_na_vez():
        comeco = time.monotonic()
        with pytest.raises(MemoryError):
            M.tentar(fazer)
        assert time.monotonic() - comeco < 1.0
    assert len(vezes) == 3


def test_d1188_erro_que_nao_e_memoria_nao_passa_pela_fila():
    """Com outra página na vez, o erro que não é falta de memória é tentado de novo na hora, num fio de trás."""
    from core import motor_da_pagina as M

    vezes = []

    def fazer():
        vezes.append(1)
        raise ValueError("de mentira")
    with _outra_pagina_na_vez():
        comeco = time.monotonic()
        fio = _EmOutroFio(lambda: M.tentar(fazer))
        fio.acabar(10)
        assert time.monotonic() - comeco < 1.0
    assert isinstance(fio.erro, ValueError) and len(vezes) == 3


def test_d1188_o_prazo_da_fila_acaba_e_a_pagina_e_tentada_assim_mesmo(pdf, monkeypatch, falhar):  # noqa: F811
    """A página da vez não acaba nunca: passado o prazo (aqui encurtado; no programa, 120 s), a que espera tenta as outras vezes
    e fica com o aviso. O prazo é um só para as três tentativas."""
    from core import motor_da_pagina as M

    monkeypatch.setattr(M, "ESPERA_NA_FILA_S", 1.5, raising=False)
    projeto = _projeto_com(pdf, "letras_com_a_cor")
    erro = falhar("letras_com_a_cor")
    voltas = []
    verdadeira = M.parar_se_ninguem_quer
    monkeypatch.setattr(M, "parar_se_ninguem_quer", lambda: (voltas.append(time.monotonic()), verdadeira()))
    with _outra_pagina_na_vez():
        fio = _EmOutroFio(lambda: _desenhar(projeto))
        fio.acabar(90)
    assert fio.erro is None and fio.resultado is not None
    assert erro.vezes == 3
    assert _frases_do_aviso(projeto)
    na_espera = [b for a, b in zip(voltas, voltas[1:]) if 0.09 < b - a < 0.3]
    assert len(na_espera) >= 5 and na_espera[-1] - na_espera[0] < 2.5, "não esperou, ou esperou o prazo mais de uma vez"


def test_d1188_um_tentar_dentro_do_outro_nao_espera_por_si_mesmo():
    """Quem está com a vez chama outra conta que também repete (o preparo da página chama o Dividir, por exemplo): a de dentro
    não entra na fila, senão esperaria por ela mesma."""
    from core import motor_da_pagina as M

    vezes = []

    def dentro():
        vezes.append(1)
        raise MemoryError("de mentira")
    fio = _EmOutroFio(lambda: M.tentar(lambda: M.tentar(dentro)))
    fio.acabar(5)
    assert isinstance(fio.erro, MemoryError) and len(vezes) == 3


def test_d1188_o_pdf_com_todas_as_paginas_sem_memoria_termina_e_sai_igual(pdf, tmp_path, monkeypatch):  # noqa: F811
    """O PDF com quatro páginas ao mesmo tempo, e a primeira tentativa de todas sem memória: nada trava, uma de cada vez é
    tentada de novo, e o PDF sai ponto por ponto igual ao feito sem erro."""
    from core import nucleos
    from tests.test_motor_da_previa import _paginas_do_pdf

    monkeypatch.setattr(nucleos, "quantos_trabalhadores", lambda *a, **k: 4)
    projeto = _projeto_com(pdf, "biblioteca_do_preto")
    certas = _paginas_do_pdf(projeto, tmp_path / "certo.pdf", monkeypatch)
    projeto = _projeto_com(pdf, "biblioteca_do_preto")
    juntas = _so_as_repeticoes(monkeypatch)
    ja, verdadeira = set(), P._preparar_a_pagina

    def preparar(projeto_, doc, folha, pagina, *a, **k):
        if pagina.indice not in ja:
            ja.add(pagina.indice)
            raise MemoryError("de mentira")
        return verdadeira(projeto_, doc, folha, pagina, *a, **k)
    monkeypatch.setattr(P, "_preparar_a_pagina", preparar)
    fio = _EmOutroFio(lambda: _paginas_do_pdf(projeto, tmp_path / "saida.pdf", monkeypatch))
    fio.acabar(170)
    assert fio.erro is None, repr(fio.erro)
    assert len(juntas) == len(projeto.paginas) and max(juntas) == 1, juntas
    assert len(fio.resultado) == len(certas)
    for n, (saiu, certa) in enumerate(zip(fio.resultado, certas)):
        assert np.array_equal(saiu, certa), f"a página {n + 1} saiu diferente"


def _as_imagens(monkeypatch) -> list:
    """Referências fracas de toda folha aberta e de toda página preparada: dizem se elas ainda estão na memória."""
    import weakref

    import core.pdf_io

    vistas = []

    def olhando(verdadeira, qual):
        def nova(*a, **k):
            feita = verdadeira(*a, **k)
            vistas.append(weakref.ref(qual(feita)))
            return feita
        return nova
    abrir = olhando(core.pdf_io.pagina_para_array, lambda img: img)
    monkeypatch.setattr(core.pdf_io, "pagina_para_array", abrir)
    monkeypatch.setattr(P, "pagina_para_array", abrir)
    monkeypatch.setattr(P, "_preparar_a_pagina", olhando(P._preparar_a_pagina, lambda preparada: preparada.imagem))
    return vistas


def _sem_memoria_em(monkeypatch, modulo, nome: str) -> None:
    """A conta anda (a folha é aberta e tudo é feito) e, no fim, falta memória."""
    verdadeira = getattr(modulo, nome)

    def nova(*a, **k):
        verdadeira(*a, **k)
        raise MemoryError("de mentira")
    monkeypatch.setattr(modulo, nome, nova)


def _os_que_param(projeto, monkeypatch, tmp_path) -> dict:
    """Tudo o que roda por trás com um Cancelar (ou "parar"): nome -> (a função que falha, fazer(cancelado))."""
    from core import automatico as A
    from core import zonas_na_folha
    from core.pdf_io import abrir_pdf

    projeto.caminho_saida = str(tmp_path / "saida.pdf")

    def com_o_livro(fazer):
        doc = abrir_pdf(projeto.caminho_entrada)
        try:
            return fazer(doc)
        finally:
            doc.close()
    monkeypatch.setattr(zonas_na_folha, "paginas_por_converter", lambda p: list(p.paginas))
    monkeypatch.setattr(zonas_na_folha, "geometria_valida", lambda g: False)
    pedido = A.Pedido([A.ENDIREITAR], {})
    return {
        "o PDF": ((P, "_desenhar_uma_vez"), lambda c: P.processar(projeto, cancelado=c)),
        "a análise": ((P, "_analisar_a_folha_uma_vez"), lambda c: P.analisar_projeto(projeto, cancelado=c)),
        "o tamanho do livro": ((P, "_medir_o_tamanho_da_pagina"), lambda c: P.medir_conteudo_do_livro(projeto, cancelado=c)),
        "as margens": ((P, "tamanho_da_pagina_pronta"), lambda c: com_o_livro(
            lambda doc: P.medir_o_livro_para_as_margens(projeto, doc, projeto.paginas, cancelado=c))),
        "as marcações": ((P, "_so_a_geometria"), lambda c: P.converter_zonas_do_livro(projeto, cancelado=c)),
        "o Automático": ((A, "_medir_a_folha_uma_vez"), lambda c: A.medir(A.fotografar(projeto, pedido), cancelado=c)),
        "o depois do Automático": ((P, "_desenhar_uma_vez"), lambda c: com_o_livro(
            lambda doc: A.depois_da_pagina(doc, A.copia_para_a_previa(projeto), pedido, 0, 110, cancelado=c))),
    }


@pytest.mark.parametrize("qual", ["o PDF", "a análise", "o tamanho do livro", "as margens", "as marcações", "o Automático",
                                  "o depois do Automático"])
def test_d1188_quem_espera_na_fila_larga_as_imagens_e_sai_no_cancelar(pdf, tmp_path, monkeypatch, qual):  # noqa: F811
    """Faltou memória e outra página está com a vez. Enquanto espera, a folha aberta e a página preparada já saíram da memória
    (sem a limpeza do Python ajudando), e o Cancelar para na hora, sem fazer mais nada."""
    import gc

    from core import nucleos

    monkeypatch.setattr(nucleos, "quantos_trabalhadores", lambda *a, **k: 2)
    projeto = _projeto_com(pdf, "conteudo")
    onde, fazer = _os_que_param(projeto, monkeypatch, tmp_path)[qual]
    imagens = _as_imagens(monkeypatch)
    _sem_memoria_em(monkeypatch, *onde)
    cancelou = []
    gc.collect()
    gc.disable()
    try:
        with _outra_pagina_na_vez():
            fio = _EmOutroFio(lambda: fazer(lambda: bool(cancelou)))
            juntos = 2 if qual in ("o PDF", "a análise") else 1
            _esperar(lambda: _na_fila() == juntos, "as páginas na fila", 60)
            assert imagens, "nenhuma folha foi aberta: o teste não provou nada"
            vivas = [i for i, r in enumerate(imagens) if r() is not None]
            abertas = len(imagens)
            assert not vivas, f"esperando a vez com {len(vivas)} imagens de {abertas} na memória"
            cancelou.append(1)
            comeco = time.monotonic()
            fio.acabar(5)
            assert time.monotonic() - comeco < 1.5
        assert len(imagens) == abertas, "abriu outra folha depois do Cancelar"
    finally:
        gc.enable()
    if qual == "as marcações":
        assert fio.erro is None and fio.resultado == 0
    else:
        assert isinstance(fio.erro, P.Cancelou), repr(fio.erro)
    assert not (tmp_path / "saida.pdf").exists()


@pytest.mark.parametrize("como", ["vai para longe", "abre outro livro", "fecha o programa"])
@pytest.mark.parametrize("o_que", ["a página grande", "o desentortar por trás"])
def test_d1188_na_tela_quem_espera_na_fila_larga_as_imagens_e_sai(janela, pdf, tmp_path, monkeypatch, falhar,  # noqa: F811
                                                                 o_que, como):
    """A página da tela esperando a vez: a janela continua respondendo, as imagens dela saem da memória, e ela para na hora
    quando a pessoa vai para longe, abre outro livro ou fecha o programa."""
    import shutil

    from tests.test_motor_da_previa_parte3 import _livro_pequeno

    livro = tmp_path / "comprido.pdf"
    _livro_pequeno(livro, 8)
    shutil.copy(livro, tmp_path / "outro.pdf")
    janela.abrir_livro(str(livro))
    janela.show()
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas is not None and tela.previas.ja_pronta(0, tela._dpi_atual) is not None, "a página 1")
    _assentar(tela)
    imagens = _as_imagens(monkeypatch)
    erro = falhar("desentortar")
    with _outra_pagina_na_vez():
        if o_que == "a página grande":
            _por(tela, "desentortar")
        else:
            for campo, valor in FERRAMENTAS["desentortar"][0].items():
                setattr(tela.projeto.paginas[0], campo, valor)
            _sem_memorias()
            assert tela.previas.pedir_desentortar(0)
        _esperar(lambda: _na_fila() >= 1, "a página na fila", 60)
        assert erro.vezes and imagens
        esperando = _na_fila()
        _esperar(lambda: not [r for r in imagens if r() is not None] or _na_fila() != esperando, "as imagens saírem", 10)
        assert _na_fila() == esperando and not [r for r in imagens if r() is not None]
        assert _maior_parada(1.0) < 0.5, "a janela parou"
        erro.passou()
        comeco = time.monotonic()
        if como == "vai para longe":
            tela._ir_para(7)
            _esperar(lambda: _na_fila() == 0, "a página sair da fila", 5)
        elif como == "abre outro livro":
            janela.abrir_livro(str(tmp_path / "outro.pdf"))
        else:
            janela.close()
        assert _na_fila() == 0
        assert time.monotonic() - comeco < 4.0


def _maior_parada(segundos: float) -> float:
    """O maior tempo que a janela passou sem responder, nestes segundos."""
    maior, antes = 0.0, time.monotonic()
    fim = antes + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        agora = time.monotonic()
        maior, antes = max(maior, agora - antes), agora
        time.sleep(0.005)
    return maior


@pytest.mark.parametrize("depois", ["a outra acaba", "a pessoa arrasta a linha", "fecha o programa"])
def test_d1188_o_tentar_de_novo_do_corte_a_mao_nao_para_a_janela(janela, tmp_path, monkeypatch, ligeiro, depois):  # noqa: F811
    """Falta memória no motor de corte e outra página está com a vez. O clique no "Tentar de novo" da folha dividida à mão volta
    na hora, a bolinha gira, o botão fica desligado e um segundo clique não começa outra conta. Quando chega a vez, o corte vai
    para onde o motor corta; se a pessoa arrastou a linha antes, fica a dela; fechando o programa, a conta para. Antes a conta era
    no fio da tela: com a fila, a janela pararia até 2 minutos (31/12/2026)."""
    from ui.tela_conferir import ABA_CORTE

    tela, erro, certo = _dividida_a_mao_com_a_falha(janela, tmp_path, monkeypatch)
    da_reserva = tela.projeto.folhas[0].posicao_corte
    botao = _o_aviso("Dividir", 1)
    antes = erro.vezes
    with _outra_pagina_na_vez() as outra:
        comeco = time.monotonic()
        botao.click()
        assert time.monotonic() - comeco < 0.5, "o clique segurou a janela"
        _esperar(lambda: _na_fila() == 1, "a conta na fila", 30)
        assert erro.vezes == antes + 1
        assert _maior_parada(1.0) < 0.5, "a janela parou"
        assert tela.bolinha_da_pagina.carregando, "a bolinha não gira"
        assert tela.visualizadores[ABA_CORTE].lendo_a_linha, "falta o \"atualizando...\" na folha"
        assert [a[2].isEnabled() for a in _avisos()] == [False], "o botão continua ligado"
        tela._tentar_de_novo(0)
        _maior_parada(0.5)
        assert _na_fila() == 1 and erro.vezes == antes + 1, "começou outra conta"
        erro.passou()
        if depois == "fecha o programa":
            comeco = time.monotonic()
            janela.close()
            assert _na_fila() == 0 and time.monotonic() - comeco < 4.0
            assert tela.projeto.folhas[0].posicao_corte == da_reserva
            return
        if depois == "a pessoa arrasta a linha":
            tela._mover_corte(0.41)
        outra.acabar()
    _esperar(lambda: not tela._dividindo_de_novo, "a conta acabar", 30)
    _esperar(lambda: not _avisos(), "o aviso sair da folha")
    _assentar(tela)
    _maior_parada(0.6)
    esperado = 0.41 if depois == "a pessoa arrasta a linha" else certo
    assert tela.projeto.folhas[0].posicao_corte == pytest.approx(esperado, abs=1e-3), (certo, da_reserva)
    assert not tela.bolinha_da_pagina.carregando


@pytest.mark.parametrize("depois", ["muda a opção", "fecha a tela cheia"])
def test_d1188_a_tela_cheia_dos_filtros_nao_segura_a_fila(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro, depois):  # noqa: F811
    """Uma opção mexida na tela cheia dos filtros, com a ferramenta sem memória e outra página na vez: mudar a opção ou fechar a
    tela cheia tira aquele desenho da fila na hora."""
    from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia

    tela = _abrir(janela, pdf, tmp_path)
    _sem_memorias()
    erro = falhar("letras_com_a_cor")
    outra_janela = FiltrosEmTelaCheia(tela, parent=janela)
    outra_janela.show()
    try:
        with _outra_pagina_na_vez():
            outra_janela.escolher(PRETO_E_BRANCO)
            outra_janela._guardar_opcao("letras_com_a_cor", True)
            _esperar(lambda: _na_fila() == 1, "o desenho na fila", 90)
            assert erro.vezes == 1
            if depois == "muda a opção":
                outra_janela._guardar_opcao("letras_com_a_cor", False)
            else:
                outra_janela.close()
            _esperar(lambda: _na_fila() == 0, "o desenho sair da fila", 5)
            assert erro.vezes == 1
    finally:
        outra_janela.close()
    _assentar(tela)
