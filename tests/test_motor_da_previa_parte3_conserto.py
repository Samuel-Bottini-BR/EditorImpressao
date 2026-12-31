"""Motor da prévia, terceira parte, conserto: a figurinha de um momento só (D-1041, D-547, D-649) e nada guardado com erro
(D-1188, D-065, D-1048). Ordem em relatorios/motor-da-previa-parte3-2026-12-23/ORDEM-conserto-2.md.

OS DEFEITOS (Lista de bugs, 26/12 e 30/12/2026, conferência da terceira parte):
  1. "Com Margens iguais ligada, depois de dois Ctrl+Z seguidos, uma figurinha pode ficar com a margem errada até o livro
     ser reaberto." A causa: a chave da figurinha levava QUANTAS VEZES as margens foram medidas, e não a conta delas; e o
     desenho usava a conta da hora do pedido, com a página da hora do desenho.
  2. A página desenhada com uma ferramenta que falhou era guardada no disco (e nas memórias do programa) como certa: ao
     reabrir o livro ela voltava com o erro, e o PDF feito na mesma sessão também saía com ele.

O QUE SE COBRA AQUI: as figurinhas são as do PDF depois das mudanças seguidas; a página feita com erro não é guardada em
lugar nenhum; e o que não falhou CONTINUA guardado (a página sem falha, a gravura em preto e branco puro que a pessoa
escolheu, e a página que o PDF não deixa tirar o fundo voltam do disco sem desenhar). O aviso na tela, o botão e os
caminhos estão em tests/test_decisoes_d1188_ferramenta_que_falha.py.

PEÇA DE MENTIRA: o erro da ferramenta é posto de propósito (`falhar`, naquele arquivo). O programa, o disco e o PDF são os
de verdade.

Arriscado: comparar com um desenho aproveitado das memórias (`_sem_memorias` antes de fazer o PDF de comparação).
"""

from __future__ import annotations

import time

import numpy as np
import pytest

pytest.importorskip("PySide6")
pytest.importorskip("fitz")

from PySide6.QtCore import QCoreApplication  # noqa: E402

from core import paginas_guardadas as G  # noqa: E402
from core import pipeline as P  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO, TIRAR_FUNDO  # noqa: E402
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401, E402 - fixtures
from tests.test_decisoes_d1188_ferramenta_que_falha import (  # noqa: E402
    COM_MODELO,
    POUCAS,
    _abrir,
    _por,
    _sem_memorias,
    falhar,  # noqa: F401 - fixture
    ligeiro,  # noqa: F401 - fixture
)
from tests.test_motor_da_previa import pdf  # noqa: F401, E402 - fixture
from tests.test_motor_da_previa_na_tela import tela  # noqa: F401, E402 - fixture
from tests.test_motor_da_previa_parte3 import (  # noqa: F401, E402
    _assentar,
    _conferir,
    _da_grade,
    _da_tira,
    _diferenca,
    _esperar,
    _no_pdf,
    desenhadas,
)


# --- 1. a figurinha de um momento só -----------------------------------------------------------------------------

def _viver(segundos: float) -> None:
    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        time.sleep(0.005)


def _acalmar(tela) -> None:
    """Nada sendo desenhado NEM medido (as margens são medidas por outra tarefa, por trás)."""
    while True:
        _assentar(tela)
        tarefa = getattr(tela, "_tarefa_das_margens", None)
        if tarefa is None or not tarefa.isRunning():
            _viver(0.3)
            if tarefa is getattr(tela, "_tarefa_das_margens", None):
                _assentar(tela)
                return
        _viver(0.1)


def _com_margens(tela) -> None:
    tela._mudar_margens_iguais(True)
    tela.ir_para_pagina(2)
    _acalmar(tela)


@pytest.mark.parametrize("onde", ["tira", "Todas as páginas"])
def test_tem_que_barrar_margens_iguais_e_dois_desfazer_a_figurinha_e_a_do_pdf(tela, tmp_path, monkeypatch, onde):  # noqa: F811
    """O defeito 1: Margens iguais; a página 3 é cortada e girada, e dois Ctrl+Z seguidos desfazem as duas coisas. As
    figurinhas têm de ficar com a margem do PDF. Falha no código antigo: a da página 3 ficava com a margem velha."""
    _com_margens(tela)
    tela._mover_recorte((0.1, 0.1, 0.8, 0.8))
    _acalmar(tela)
    tela._girar()
    _acalmar(tela)
    if onde == "Todas as páginas":
        tela.miniaturas.botao_ver_todas.click()
        _acalmar(tela)
    tela.desfazer()
    _viver(0.4)
    tela.desfazer()
    _acalmar(tela)
    pega = _da_tira if onde == "tira" else _da_grade
    minhas = [pega(tela, i) for i in range(3)]             # antes do PDF: ele mede as margens por conta própria
    do_pdf = _no_pdf(tela, tmp_path, monkeypatch)
    _conferir([_diferenca(f"{onde}, página {i + 1} (Margens iguais, cortada, girada e dois Ctrl+Z)", minhas[i], do_pdf[i])
               for i in range(3)])


def test_tem_que_barrar_a_chave_da_figurinha_muda_com_a_conta_das_margens(tela):  # noqa: F811
    """A causa do defeito 1, sozinha: outra conta das margens é outra chave, mesmo sem uma medida nova. Falha no código
    antigo: a chave só contava quantas vezes as margens tinham sido medidas."""
    _com_margens(tela)
    for indice in (0, 1, 2):                              # as três do mesmo tamanho, menores; a 3 por último
        tela.ir_para_pagina(indice)
        tela._mover_recorte((0.1, 0.1, 0.8, 0.8))
        _acalmar(tela)
    tela.desfazer()                                       # a 3 volta a ser a maior: as medidas já são conhecidas
    _acalmar(tela)
    conta, chave = tela._conta_das_margens(), tela._chave_da_miniatura(0)
    tela.refazer()
    outra_conta, outra_chave = tela._conta_das_margens(), tela._chave_da_miniatura(0)
    assert conta is not None and outra_conta is not None
    assert conta.tamanho_do_livro != outra_conta.tamanho_do_livro, "a folha do livro não mudou: o teste não provou nada"
    assert chave != outra_chave, "a página 1 sai em outro lugar da folha, e a chave da figurinha dela é a mesma"


def test_a_fotografia_leva_o_livro_inteiro_daquele_momento(tela):  # noqa: F811
    """O desenho de uma página lê as outras (o tamanho do livro, as margens): mexer nelas DEPOIS da fotografia não pode
    mudar o que o desenho vê. Falha no código antigo: a fotografia copiava só a página dela."""
    from core.motor_da_pagina import Fotografia

    foto = Fotografia(tela.projeto, 0)
    outra, folha = tela.projeto.paginas[2], tela.projeto.folhas[2]
    era = outra.recorte, folha.rotacao
    outra.recorte, folha.rotacao = (0.3, 0.3, 0.2, 0.2), 90
    try:
        assert (foto.projeto.paginas[2].recorte, foto.projeto.folhas[2].rotacao) == era
        assert foto.projeto.paginas_ativas[2] is foto.projeto.paginas[2]
        assert foto.pagina is foto.projeto.paginas[0] and foto.folha is foto.projeto.folhas[0]
        assert foto.ainda_e_a_mesma()
    finally:
        outra.recorte, folha.rotacao = era


# --- 2. nada guardado com erro -----------------------------------------------------------------------------------

# as ferramentas que deixavam o erro na memória do programa (core/pipeline): o PDF da mesma sessão saía com ele
NA_MEMORIA = ["endireitar", "desentortar", "figuras_no_tirar_fundo", "conteudo"]
# nestas o erro não ficava na memória já no código antigo (conserto/provas-no-codigo-antigo.txt): têm de continuar assim
NUNCA_NA_MEMORIA = ["tirar_fundo", "modelo_no_tirar_fundo"]


@pytest.mark.parametrize("ferramenta", NA_MEMORIA)
def test_tem_que_barrar_o_pdf_da_mesma_sessao_de_uma_falha_que_passou(janela, pdf, tmp_path, monkeypatch, falhar,  # noqa: F811
                                                                    ligeiro, ferramenta):
    """O mesmo de _o_pdf_da_mesma_sessao, nas ferramentas que falhavam no código antigo."""
    _o_pdf_da_mesma_sessao(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta)


@pytest.mark.parametrize("ferramenta", NUNCA_NA_MEMORIA)
def test_d1188_o_pdf_da_mesma_sessao_continua_certo(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro, ferramenta):  # noqa: F811
    _o_pdf_da_mesma_sessao(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta)


def _o_pdf_da_mesma_sessao(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta) -> None:  # noqa: F811
    """A ferramenta falhou até desistir; depois a memória voltou. O PDF feito SEM fechar o programa é o de um programa
    recém-aberto. Falha no código antigo: o resultado do erro ficava na memória da sessão, e o PDF saía com ele."""
    tela = _abrir(janela, pdf, tmp_path, ferramenta)
    erro = falhar(ferramenta)
    _por(tela, ferramenta)
    _assentar(tela)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    erro.passou()
    antes = erro.chamadas
    da_sessao = _no_pdf(tela, tmp_path, monkeypatch)
    assert erro.chamadas > antes, "o PDF nem chamou a ferramenta: usou o que ficou na memória, feito com o erro"
    _sem_memorias()
    certo = _no_pdf(tela, tmp_path, monkeypatch)
    _conferir([_diferenca(f"PDF da mesma sessão, página {i + 1} ({ferramenta})", da_sessao[i], certo[i])
               for i in range(len(certo))])


@pytest.mark.parametrize("ferramenta", [f for f in POUCAS if f not in COM_MODELO])
def test_tem_que_barrar_a_pagina_com_erro_nao_vai_para_o_disco(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro,  # noqa: F811
                                                             ferramenta):
    """O mesmo de _nao_vai_para_o_disco, nas ferramentas que não precisam de `modelos/`."""
    _nao_vai_para_o_disco(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta)


@pytest.mark.parametrize("ferramenta", COM_MODELO)
def test_d1188_a_pagina_com_erro_do_modelo_nao_vai_para_o_disco(janela, pdf, tmp_path, monkeypatch, falhar, ligeiro,  # noqa: F811
                                                              ferramenta):
    _nao_vai_para_o_disco(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta)


def _nao_vai_para_o_disco(janela, pdf, tmp_path, monkeypatch, falhar, ferramenta) -> None:  # noqa: F811
    """O defeito 2: a ferramenta falha até desistir, o livro é fechado e reaberto já sem o erro. A página reaberta é a
    do PDF. Falha no código antigo: ela voltava do disco com o erro."""
    tela = _abrir(janela, pdf, tmp_path, ferramenta)
    erro = falhar(ferramenta)
    _por(tela, ferramenta)
    _assentar(tela)
    assert erro.vezes, "o erro de mentira não foi alcançado: o teste não provou nada"
    assert G.esperar_gravacoes(60)
    janela._salvar_agora()
    erro.passou()
    _sem_memorias()                                      # programa novo: só o disco lembra
    desenhos = []
    desenhar = P._desenhar_a_pagina
    monkeypatch.setattr(P, "_desenhar_a_pagina",
                        lambda doc, projeto, pagina, *a, **k: desenhos.append(pagina.indice) or desenhar(doc, projeto, pagina, *a, **k))
    janela.abrir_livro(str(tmp_path / "livro.pdf"))
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas.ja_pronta(0, tela._dpi_atual) is not None, "a página 1 depois de reabrir")
    assert 0 in desenhos, "a página 1 voltou do disco, com o erro, sem ser desenhada de novo"
    _assentar(tela)
    da_tela = tela.previas.ja_pronta(0, tela._dpi_atual)
    _sem_memorias()
    _conferir([_diferenca(f"página 1 depois de reabrir ({ferramenta})", da_tela, _no_pdf(tela, tmp_path, monkeypatch)[0])])


def _reabrir_sem_desenhar(janela, tela, tmp_path, desenhadas, nome: str) -> None:  # noqa: F811
    real = tela.previas.em_tamanho_real(0, pedir=False).copy()
    assert G.esperar_gravacoes(60)
    janela._salvar_agora()
    desenhadas.clear()
    janela.abrir_livro(str(tmp_path / "livro.pdf"))
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas.ja_pronta(0, tela._dpi_atual) is not None, f"a página 1 ({nome})")
    assert not [d for d in desenhadas if d[0] == 0], f"{nome}: a página 1 foi desenhada de novo ao reabrir"
    assert np.array_equal(tela.previas.em_tamanho_real(0, pedir=False), real), f"{nome}: voltou outra imagem"


@pytest.mark.parametrize("campos", [
    {"filtro": MELHORAR}, {"filtro": MAGICO_PRO},
    # a gravura em preto e branco puro que a pessoa escolheu ("Respeitar as gravuras achadas" desmarcada): feia ou não, é
    # escolha, e não falha (D-588)
    {"filtro": PRETO_E_BRANCO, "respeitar_gravuras_achadas": False},
    # o PDF deste livro não tem camadas: o "Tirar o fundo" não tira, por regra, e isso também não é falha
    {"filtro": TIRAR_FUNDO},
], ids=["Melhorar", "Mágico pro", "gravura estourada escolhida", "o PDF não deixa tirar o fundo"])
def test_d065_o_que_nao_falhou_continua_guardado_no_disco(janela, pdf, tmp_path, desenhadas, campos):  # noqa: F811
    """O conserto não pode desconfiar da imagem: o que saiu sem falha volta do disco sem desenhar, como antes."""
    tela = _abrir(janela, pdf, tmp_path)
    tela._registrar("ajuste_filtro", "pagina", [0], dict(campos), "prova")
    _assentar(tela)
    _reabrir_sem_desenhar(janela, tela, tmp_path, desenhadas, str(campos))
