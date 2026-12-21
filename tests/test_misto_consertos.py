"""Consertos do modo Misto pedidos pelo parecer do verificador (05/10/2026).

Parecer: relatorios/conferir/misto-no-programa-2026-10-05/verificador/
parecer-verificador-misto-no-programa.md. Um bloco por conserto:

1. Alerta "Tem cor" falso com "So as letras" ligada (bug Misto 1, print 14):
   com o Misto, a ilustracao sai em cor, entao o alerta "o preto e branco vai
   perder a ilustracao" (e o botao "usar Magico pro nesta") nao vale. Volta
   quando "So as letras" e desligada. O "Para revisar" acompanha.

Testes de maquina, sem janela na tela (tests/conftest.py).
"""

from __future__ import annotations

import pytest

fitz = pytest.importorskip("fitz")

from core import analise, misto, pipeline  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, ORIGINAL, PRETO_E_BRANCO  # noqa: E402
from modelos import ConfigFolha, ConfigPagina, Projeto  # noqa: E402
from tests.test_mesmo_livro_outro_caminho import (  # noqa: F401, E402 - fixtures
    _pdf,
    app,
    janela,
    pasta,
)


@pytest.fixture(autouse=True)
def leitor_rapido(monkeypatch):
    """As previas de fundo nao chamam o leitor de texto de verdade."""
    monkeypatch.setattr(pipeline.linhas_do_texto, "linhas_da_pagina", lambda *a, **k: [])
    monkeypatch.setattr(pipeline.linhas_do_texto, "aquecer_em_segundo_plano", lambda: None)


def _pdf_com_cor(pasta, folhas: int = 4, coloridas=(0,)):
    """PDF de `folhas` folhas com texto; as de `coloridas` com um bloco
    vermelho grande (a "ilustracao")."""
    (pasta / "livros").mkdir(exist_ok=True)
    caminho = pasta / "livros" / "Livro com cor.pdf"
    doc = fitz.open()
    for i in range(folhas):
        pagina = doc.new_page(width=400, height=560)
        for linha in range(12):
            pagina.insert_text((40, 60 + 30 * linha), f"folha {i} linha {linha} texto",
                               fontsize=14)
        if i in coloridas:
            pagina.draw_rect(fitz.Rect(60, 200, 340, 420), color=(0.8, 0.1, 0.1),
                             fill=(0.85, 0.15, 0.1))
    doc.save(str(caminho))
    doc.close()
    return caminho


def _projeto_com_cor(n: int = 4) -> Projeto:
    """Projeto em memoria: livro em Preto e branco, a pagina 0 com cor e o
    alerta "Tem cor" posto pela analise."""
    projeto = Projeto(caminho_entrada="nao-existe.pdf", filtro_padrao=PRETO_E_BRANCO,
                      dividir_folhas=False, detectar_regioes=False)
    projeto.folhas = [ConfigFolha(indice=i, dividir=False) for i in range(n)]
    projeto.paginas = [ConfigPagina(indice=i, folha=i, filtro=PRETO_E_BRANCO) for i in range(n)]
    projeto.paginas[0].tem_cor = True
    projeto.paginas[0].alertas = [analise.COR]
    return projeto


# --- 1. o alerta "Tem cor" segue o "So as letras" ------------------------------

def test_so_as_letras_do_livro_tira_o_alerta_de_cor_e_desligar_devolve():
    projeto = _projeto_com_cor()
    pagina = projeto.paginas[0]
    assert projeto.pendentes_de_revisao() == 1

    projeto.misto_so_as_letras = True
    pipeline.acertar_alertas_de_cor(projeto)
    assert analise.COR not in pagina.alertas
    assert projeto.pendentes_de_revisao() == 0

    projeto.misto_so_as_letras = False
    pipeline.acertar_alertas_de_cor(projeto)
    assert pagina.alertas == [analise.COR]
    assert projeto.pendentes_de_revisao() == 1


def test_so_as_letras_so_na_pagina():
    projeto = _projeto_com_cor()
    pagina = projeto.paginas[0]
    pagina.misto_so_as_letras = True
    pipeline.acertar_alertas_de_cor(projeto)
    assert analise.COR not in pagina.alertas
    # o livro ligado e a pagina desligada so nela: o alerta volta
    projeto.misto_so_as_letras = True
    pagina.misto_so_as_letras = False
    pipeline.acertar_alertas_de_cor(projeto)
    assert analise.COR in pagina.alertas


def test_sem_limpar_a_folha_o_misto_nao_vale_e_o_alerta_fica():
    """A mesma conta de core.pipeline._filtrar: sem "Limpar a folha" nada de
    Misto, e a pagina sai como veio - o alerta fica como a analise pos."""
    projeto = _projeto_com_cor()
    projeto.limpar = False
    projeto.misto_so_as_letras = True
    pipeline.acertar_alertas_de_cor(projeto)
    assert projeto.paginas[0].alertas == [analise.COR]


def test_pagina_sem_o_misto_nao_muda():
    """Sem "So as letras", nada muda em pagina nenhuma: nem o alerta que ja
    estava, nem pagina sem alerta (outro filtro, livro em outro filtro)."""
    projeto = _projeto_com_cor()
    projeto.paginas[1].tem_cor = True
    projeto.paginas[1].filtro = MAGICO_PRO               # escolheu outro filtro
    projeto.paginas[2].tem_cor = True
    projeto.paginas[2].alertas = [analise.COR]
    projeto.paginas[2].filtro = MELHORAR                 # "usar Magico pro" etc.
    antes = [list(p.alertas) for p in projeto.paginas]
    pipeline.acertar_alertas_de_cor(projeto)
    assert [p.alertas for p in projeto.paginas] == antes

    outro = _projeto_com_cor()
    outro.filtro_padrao = MELHORAR
    outro.paginas[0].alertas = []          # a analise nao poe o alerta fora do P&B
    pipeline.acertar_alertas_de_cor(outro)
    assert outro.paginas[0].alertas == []


def test_livro_inteiro_colorido_nao_volta_para_as_paginas():
    """Quando o "Tem cor" virou observacao do livro, desligar o Misto nao
    devolve o alerta a cada pagina (seria o contador afogado de novo)."""
    projeto = _projeto_com_cor()
    for p in projeto.paginas:
        p.tem_cor = True
        p.alertas = []
    projeto.observacoes = [analise.OBSERVACOES[analise.COR]]
    projeto.misto_so_as_letras = True
    pipeline.acertar_alertas_de_cor(projeto)
    projeto.misto_so_as_letras = False
    pipeline.acertar_alertas_de_cor(projeto)
    assert all(p.alertas == [] for p in projeto.paginas)


def test_pagina_em_branco_nao_ganha_o_alerta_de_cor():
    projeto = _projeto_com_cor()
    projeto.paginas[1].tem_cor = True
    projeto.paginas[1].alertas = [analise.EM_BRANCO]
    projeto.misto_so_as_letras = True
    pipeline.acertar_alertas_de_cor(projeto)
    projeto.misto_so_as_letras = False
    pipeline.acertar_alertas_de_cor(projeto)
    assert projeto.paginas[1].alertas == [analise.EM_BRANCO]


def test_desligar_nao_mexe_no_conferida():
    """O alerta volta como estava: pagina ja conferida continua conferida."""
    projeto = _projeto_com_cor()
    pagina = projeto.paginas[0]
    pagina.revisada = True
    projeto.misto_so_as_letras = True
    pipeline.acertar_alertas_de_cor(projeto)
    projeto.misto_so_as_letras = False
    pipeline.acertar_alertas_de_cor(projeto)
    assert pagina.alertas == [analise.COR] and pagina.revisada is True


@pytest.mark.parametrize("so_as_letras", [False, True])
def test_a_analise_ja_sai_sem_o_alerta_com_o_misto_ligado(pasta, so_as_letras):
    caminho = _pdf_com_cor(pasta)
    projeto = Projeto(caminho_entrada=str(caminho), filtro_padrao=PRETO_E_BRANCO,
                      dividir_folhas=False, detectar_regioes=False,
                      misto_so_as_letras=so_as_letras)
    pipeline.analisar_projeto(projeto)
    pagina = projeto.paginas[0]
    assert pagina.tem_cor, "o PDF de teste tinha de ter cor na folha 0"
    assert (analise.COR in pagina.alertas) is (not so_as_letras)
    assert all(analise.COR not in p.alertas for p in projeto.paginas[1:])


# --- 1. na tela de conferir ----------------------------------------------------

@pytest.fixture
def conferir_cor(app, pasta):
    """Tela de conferir na aba Filtro com 4 paginas em Preto e branco, a
    primeira com cor e o alerta "Tem cor"."""
    from historico_acoes import HistoricoAcoes
    from ui.tarefas import GerenciadorPrevias
    from ui.tela_conferir import TelaConferir

    caminho = _pdf(pasta, folhas=4)
    projeto = _projeto_com_cor()
    projeto.caminho_entrada = str(caminho)
    tela = TelaConferir()
    previas = GerenciadorPrevias(projeto.caminho_entrada, projeto, tela)
    tela.carregar(projeto, HistoricoAcoes(), previas)
    tela.barra_abas.setCurrentIndex(tela._abas_ativas.index("filtro"))
    tela.ir_para_pagina(0)
    yield tela
    previas.parar()


def _mensagem_de_cor() -> str:
    return analise.descrever(analise.COR).mensagem


def test_na_tela_o_alerta_some_com_so_as_letras_e_volta_ao_desligar(conferir_cor):
    tela = conferir_cor
    projeto = tela.projeto
    sugestao = tela.botoes_de_sugestao["filtro"]
    assert tela.texto_faixa.text() == _mensagem_de_cor()
    assert not sugestao.isHidden() and sugestao.text() == "usar Mágico pro nesta"
    assert "1 página" in tela.botao_alertas.text()
    assert "Tem cor" in tela.paineis.para_revisar.cabecalho.text() or \
        "1" in tela.paineis.para_revisar.cabecalho.text()

    # "So as letras" so nesta pagina, pela caixinha da aba Filtro
    tela.escolhas_misto.caixa.setChecked(True)
    assert analise.COR not in projeto.paginas[0].alertas
    assert tela.texto_faixa.text() != _mensagem_de_cor()
    assert sugestao.isHidden()
    assert tela.botao_alertas.text() == "tudo certo"
    assert tela.paineis.para_revisar.cabecalho.text() == "Para revisar"

    # desligar: o alerta volta, com o botao e a contagem
    tela.escolhas_misto.caixa.setChecked(False)
    assert tela.texto_faixa.text() == _mensagem_de_cor()
    assert not sugestao.isHidden()
    assert "1 página" in tela.botao_alertas.text()

    # o desfazer (volta para "ligado") e o refazer acompanham
    tela.desfazer()
    assert tela.texto_faixa.text() != _mensagem_de_cor()
    tela.desfazer()
    assert tela.texto_faixa.text() == _mensagem_de_cor()


def test_na_tela_o_livro_inteiro_e_o_todas_acertam_todas_as_paginas(conferir_cor):
    """Com "So as letras" no livro (tela "O que fazer") ou levada a todas as
    paginas ("todas"), o contador e o "Para revisar" contam todas as paginas,
    e nao so a da vez."""
    tela = conferir_cor
    projeto = tela.projeto
    projeto.paginas[2].tem_cor = True
    projeto.paginas[2].alertas = [analise.COR]
    tela.atualizar()
    assert "2 páginas" in tela.botao_alertas.text()

    projeto.misto_so_as_letras = True          # como a tela "O que fazer" grava
    tela.atualizar()
    assert tela.botao_alertas.text() == "tudo certo"
    assert all(analise.COR not in p.alertas for p in projeto.paginas)

    projeto.misto_so_as_letras = False
    tela.atualizar()
    assert "2 páginas" in tela.botao_alertas.text()

    tela.escolhas_misto.caixa.setChecked(True)  # so na pagina 0
    assert "1 página" in tela.botao_alertas.text()
    tela._filtro_em_todas()                     # leva a todas
    assert tela.botao_alertas.text() == "tudo certo"
    tela.desfazer()
    assert "1 página" in tela.botao_alertas.text()


def test_misto_desligado_a_tela_mostra_o_alerta_como_antes(conferir_cor):
    tela = conferir_cor
    tela.ir_para_pagina(1)
    tela.ir_para_pagina(0)
    assert tela.texto_faixa.text() == _mensagem_de_cor()
    assert tela.projeto.paginas[0].alertas == [analise.COR]
    assert misto.opcoes_da_pagina(tela.projeto, tela.projeto.paginas[0]) is None


# --- 2. o cartao "Preto e branco" da aba Filtro mostra o Misto -----------------
#
# Bug Misto 2 do verificador (05/10, prints 09 e 10): numa pagina Original, o
# cartao "Preto e branco" mostrava a gravura em preto e branco (o filtro puro
# na amostra, ui/tarefas._TarefaCartoes) e, escolhido, a pagina saia com ela
# em cor (o Misto). Agora o cartao e a pagina desenhada pelo programa com o
# Misto (core.pipeline.renderizar_com_filtro), numa tarefa de previa.

@pytest.fixture
def conferir_original(app, pasta):
    """Aba Filtro com 3 paginas no Original; o livro em Preto e branco."""
    from historico_acoes import HistoricoAcoes
    from ui.tarefas import GerenciadorPrevias
    from ui.tela_conferir import TelaConferir

    caminho = _pdf(pasta, folhas=3)
    projeto = Projeto(caminho_entrada=str(caminho), filtro_padrao=PRETO_E_BRANCO,
                      dividir_folhas=False, detectar_regioes=False)
    projeto.folhas = [ConfigFolha(indice=i, dividir=False) for i in range(3)]
    projeto.paginas = [ConfigPagina(indice=i, folha=i, filtro=ORIGINAL) for i in range(3)]
    tela = TelaConferir()
    previas = GerenciadorPrevias(projeto.caminho_entrada, projeto, tela)
    tela.carregar(projeto, HistoricoAcoes(), previas)
    tela.barra_abas.setCurrentIndex(tela._abas_ativas.index("filtro"))
    tela.ir_para_pagina(0)
    yield tela
    previas.parar()


def _espiar_o_cartao(tela, chave=PRETO_E_BRANCO):
    """Anota cada imagem posta no cartao (a ultima e a que ele mostra)."""
    postas: list = []
    cartao = tela.cartoes[chave]
    original = cartao.definir_amostra

    def definir(img):
        postas.append(img)
        original(img)

    cartao.definir_amostra = definir
    return postas


def _esperar(condicao, segundos: float = 30.0) -> bool:
    import time

    from PySide6.QtWidgets import QApplication

    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QApplication.processEvents()
        if condicao():
            return True
        time.sleep(0.02)
    return False


def test_cartao_pb_com_so_as_letras_vem_do_programa(conferir_original, monkeypatch):
    """Bug Misto 2 (05/10/2026): com "Só as letras" valendo, o cartão "Preto e
    branco" mostra a página como ela sai escolhendo o Preto e branco, com o
    "Só as letras" (o Misto), e não o filtro puro.

    Desde o motor da prévia, segunda parte (D-1041, D-1045; acerto aprovado
    pelo Samuel em 19/12/2026, D-1081): cada cartão é a página do PDF com o
    filtro dele, desenhada na resolução do PDF e diminuída uma vez a
    DPI_AMOSTRA_DOS_CARTOES. Antes o cartão vinha de um desvio próprio
    (pedido a 110 por polegada) e o teste trocava o desenho por uma imagem
    fixa; agora é o programa de verdade (GerenciadorPrevias), e o teste cobra:
    (1) o desenho do cartão passou pelo "Só as letras" (core/pipeline.
    _filtrar_no_misto, espiado sem trocar nada: a função de verdade roda);
    (2) o cartão é a página do PDF no Preto e branco, diminuída, ponto por
    ponto; (3) nenhuma imagem posta depois passa por cima dela."""
    import threading

    from tests.test_decisoes_filtro_automatico import _bgr, _do_pdf_diminuida
    from tests.test_motor_da_previa_parte2 import _assentar   # espera a tela parar de desenhar
    from ui.tela_conferir import DPI_AMOSTRA_DOS_CARTOES

    tela = conferir_original
    projeto = tela.projeto
    no_misto: list = []
    de_verdade = pipeline._filtrar_no_misto

    def espiar(projeto_, pagina, *a, **k):
        no_misto.append((pagina.filtro, threading.current_thread() is threading.main_thread()))
        return de_verdade(projeto_, pagina, *a, **k)

    monkeypatch.setattr(pipeline, "_filtrar_no_misto", espiar)
    postas = _espiar_o_cartao(tela)
    projeto.misto_so_as_letras = True
    tela.atualizar()
    _assentar(tela, lambda: bool(postas) and postas[-1] is not None, "o cartao")
    assert (PRETO_E_BRANCO, False) in no_misto, f"o cartao nao passou pelo So as letras: {no_misto}"
    esperado = _do_pdf_diminuida(projeto, projeto.paginas[0], PRETO_E_BRANCO, DPI_AMOSTRA_DOS_CARTOES)
    import numpy as np

    assert np.array_equal(_bgr(postas[-1]), esperado), "o cartao nao e a pagina do PDF no Preto e branco"
    tela.atualizar()
    _assentar(tela)
    assert np.array_equal(_bgr(postas[-1]), esperado), "outra imagem passou por cima do cartao"
    assert projeto.paginas[0].filtro == ORIGINAL, "o cartao nao pode mudar a pagina"


def test_cartao_pb_sem_so_as_letras_continua_o_filtro_puro(conferir_original, monkeypatch):
    """Sem "Só as letras", o cartão "Preto e branco" é o Preto e branco puro,
    sem o Misto.

    Desde o motor da prévia, segunda parte (D-1041, D-1045; acerto aprovado
    pelo Samuel em 19/12/2026, D-1081): o cartão é a página do PDF no Preto e
    branco (sem "Só as letras", ela não passa pelo Misto), diminuída uma vez
    a DPI_AMOSTRA_DOS_CARTOES, ponto por ponto; e o desenho do cartão não
    passou pelo "Só as letras" (core/pipeline._filtrar_no_misto, espiado sem
    trocar nada). Antes o teste trocava o desenho por uma imagem fixa e
    cobrava a amostra da conta simples."""
    import numpy as np

    from tests.test_decisoes_filtro_automatico import _bgr, _do_pdf_diminuida
    from tests.test_motor_da_previa_parte2 import _assentar   # espera a tela parar de desenhar
    from ui.tela_conferir import DPI_AMOSTRA_DOS_CARTOES

    tela = conferir_original
    projeto = tela.projeto
    no_misto: list = []
    de_verdade = pipeline._filtrar_no_misto

    def espiar(projeto_, pagina, *a, **k):
        no_misto.append(pagina.filtro)
        return de_verdade(projeto_, pagina, *a, **k)

    monkeypatch.setattr(pipeline, "_filtrar_no_misto", espiar)
    postas = _espiar_o_cartao(tela)
    assert not projeto.misto_so_as_letras
    tela.atualizar()
    _assentar(tela, lambda: bool(postas) and postas[-1] is not None, "o cartao")
    assert not no_misto, f"sem So as letras, o cartao passou pelo Misto: {no_misto}"
    esperado = _do_pdf_diminuida(projeto, projeto.paginas[0], PRETO_E_BRANCO, DPI_AMOSTRA_DOS_CARTOES)
    assert np.array_equal(_bgr(postas[-1]), esperado), "o cartao nao e a pagina do PDF no Preto e branco"


def test_cartao_pb_com_a_pagina_ja_no_preto_e_branco_e_a_previa(conferir_original, monkeypatch):
    """No Preto e branco, o cartao dele e a propria previa (que ja passa pelo
    Misto): nada de desenhar a pagina duas vezes.

    Desde o motor da prévia, segunda parte (D-1041, D-1045; acerto aprovado
    pelo Samuel em 19/12/2026, D-1081): a prévia é a página do PDF; o cartão
    do filtro da página é ela, em tamanho real, diminuída a
    DPI_AMOSTRA_DOS_CARTOES (core/motor_da_pagina.diminuir), ponto por ponto,
    e nenhum desenho "com outro filtro" no Preto e branco é feito para ele
    (os desenhos que começam são espiados em GerenciadorPrevias._comecar, sem
    trocar nada). Antes o teste trocava o desenho por imagens fixas e contava
    os pedidos de um desvio que saiu."""
    import numpy as np

    from core.motor_da_pagina import diminuir
    from tests.test_motor_da_previa_parte2 import _assentar   # espera a tela parar de desenhar
    from ui.tela_conferir import DPI_AMOSTRA_DOS_CARTOES

    tela = conferir_original
    previas = tela.previas
    comecados: list = []
    de_verdade = previas._comecar

    def comecar(pedido):
        comecados.append((pedido.tipo, pedido.indice, pedido.filtro))
        return de_verdade(pedido)

    monkeypatch.setattr(previas, "_comecar", comecar)
    postas = _espiar_o_cartao(tela)
    tela.projeto.misto_so_as_letras = True
    tela.projeto.paginas[0].filtro = PRETO_E_BRANCO
    tela.atualizar()
    _assentar(tela, lambda: bool(postas) and postas[-1] is not None
              and previas.em_tamanho_real(0, pedir=False) is not None, "o cartao")
    assert ("com_filtro", 0, PRETO_E_BRANCO) not in comecados, \
        f"a pagina foi desenhada duas vezes no Preto e branco: {comecados}"
    real = previas.em_tamanho_real(0, pedir=False)
    esperado = diminuir(real, tela.projeto.qualidade_dpi, DPI_AMOSTRA_DOS_CARTOES)
    assert np.array_equal(postas[-1], esperado), "o cartao do Preto e branco nao e a propria pagina"


def test_cartao_pb_do_misto_chega_de_uma_tarefa_de_fundo(conferir_original):
    """De ponta a ponta, com o GerenciadorPrevias de verdade: o pedido nao
    trava a tela (volta na hora, sem imagem) e a imagem chega pelo sinal;
    e e a mesma que core.pipeline.renderizar_com_filtro da com o Misto.

    Desde o motor da prévia, segunda parte (D-1041, D-1045; acerto aprovado
    pelo Samuel em 19/12/2026, D-1081): a imagem esperada é a página do PDF
    (renderizar_com_filtro na resolução do PDF) diminuída uma vez a
    DPI_AMOSTRA_DOS_CARTOES (core/motor_da_pagina.diminuir), ponto por ponto;
    antes era um desenho a 110 por polegada, reduzido a 260 pontos de altura."""
    import time

    import numpy as np

    from tests.test_decisoes_filtro_automatico import _bgr, _do_pdf_diminuida
    from tests.test_motor_da_previa_parte2 import _assentar   # espera a tela parar de desenhar
    from ui.tela_conferir import DPI_AMOSTRA_DOS_CARTOES

    tela = conferir_original
    projeto = tela.projeto
    projeto.misto_so_as_letras = True
    projeto.misto_fora_do_texto = misto.FORA_TUDO       # sem o leitor de texto
    postas = _espiar_o_cartao(tela)
    inicio = time.monotonic()
    tela.atualizar()
    assert time.monotonic() - inicio < 2.0
    _assentar(tela, lambda: bool(postas) and postas[-1] is not None, "o cartao")
    esperado = _do_pdf_diminuida(projeto, projeto.paginas[0], PRETO_E_BRANCO, DPI_AMOSTRA_DOS_CARTOES)
    assert np.array_equal(_bgr(postas[-1]), esperado)
    assert projeto.paginas[0].filtro == ORIGINAL, "o cartao nao pode mudar a pagina"


# --- 3. o bloco AJUSTE nao fica espremido ---------------------------------------
#
# Ressalva 1 do verificador (05/10, prints 10, 11 e 17; antigo, tambem no
# ace15b2): na aba Filtro de uma pagina Original, escolher o cartao "Preto e
# branco" fazia o bloco AJUSTE (com o "So as letras" e os tres botoes) virar
# uma faixa vazia e os botoes "Aplicar em" ficarem sem texto, ate trocar de
# aba. A barra de botoes tem a altura FIXA medida na troca de aba
# (_encolher_a_barra_de_botoes); o bloco aparece depois. O mesmo conserto do
# 50b9319 (aba Marcar): medir de novo quando os controles mudam.

def _nada_espremido(tela):
    """Desde a etapa 4 do layout (20/10/2026) os controles do filtro moram no
    painel "Filtro da página" (com rolagem): a fila embaixo da página fica
    vazia, e nenhum botão do painel fica mais baixo do que precisa."""
    from PySide6.QtWidgets import QApplication, QPushButton

    for _ in range(3):
        QApplication.processEvents()
    assert tela.barra_botoes.height() == 0, "a fila embaixo da página não ficou vazia"
    painel = tela.paineis.filtro_da_pagina
    botoes = [b for b in painel.findChildren(QPushButton) if b.isVisible()]
    assert botoes
    for botao in botoes:
        assert botao.height() >= botao.sizeHint().height(), \
            f"{botao.text()!r}: {botao.height()} de altura, precisa de {botao.sizeHint().height()}"


@pytest.mark.parametrize("tamanho", [(1280, 657), (1920, 1040)])
@pytest.mark.parametrize("so_as_letras", [False, True])
def test_escolher_preto_e_branco_numa_pagina_original_nao_espreme(
        conferir_original, tamanho, so_as_letras):
    from PySide6.QtWidgets import QApplication

    from ui.widgets.paineis import ParteQueAbre

    ParteQueAbre.ABERTAS.clear()
    tela = conferir_original
    tela.projeto.misto_so_as_letras = so_as_letras
    tela.resize(*tamanho)
    tela.show()
    tela.paineis.abrir("filtro")
    QApplication.processEvents()
    assert tela.bloco_ajuste.isHidden(), "no Original o bloco AJUSTE some"
    assert not tela.frase_sem_ajuste.isHidden()
    assert tela.paineis.filtro_da_pagina.partes["letras"].isHidden()

    tela._escolher_filtro(PRETO_E_BRANCO)
    for _ in range(3):
        QApplication.processEvents()
    assert not tela.bloco_ajuste.isHidden()
    assert not tela.paineis.filtro_da_pagina.partes["letras"].isHidden()
    tela.paineis.filtro_da_pagina.partes["ajuste"].abrir()
    _nada_espremido(tela)
    if so_as_letras:
        e = tela.escolhas_misto
        assert e.caixa.isChecked() and e.lista_do_texto.isVisible()
        assert e.lista_do_texto.currentData() == misto.FORA_REDE

    # e ao voltar para o Original, as partes do Preto e branco somem
    tela._escolher_filtro(ORIGINAL)
    QApplication.processEvents()
    assert tela.paineis.filtro_da_pagina.partes["letras"].isHidden()
    assert tela.barra_botoes.height() == 0
    ParteQueAbre.ABERTAS.clear()
    tela.hide()


def test_ligar_so_as_letras_na_pagina_nao_espreme(conferir_original):
    """A lista com amostra aparece ao marcar "So as letras", sem espremer nada."""
    from PySide6.QtWidgets import QApplication

    tela = conferir_original
    tela.projeto.paginas[0].filtro = PRETO_E_BRANCO
    tela.resize(1280, 657)
    tela.show()
    tela.paineis.abrir("filtro")
    tela.atualizar()
    QApplication.processEvents()
    tela.escolhas_misto.caixa.setChecked(True)
    _nada_espremido(tela)
    tela.escolhas_misto.botao_mais.click()
    _nada_espremido(tela)
    tela.hide()


# --- 4. "So as letras" so com o Preto e branco; o resumo diz o que acontece -----
#
# Ressalvas 3 e 4 do verificador (05/10): na tela "O que fazer", "So as
# letras" aparecia mesmo com o Original escolhido, e o resumo dizia "deixar
# tudo em preto e branco" com ela marcada.

# Desde a etapa 3 da obra (26/10/2026) o "Só as letras" do livro mora na janela do
# Automático, etapa "Limpar a folha" (a tela "O que fazer" saiu do caminho), com as
# mesmas regras; "o resumo" é a frase de baixo da janela.

def _escolher_no_livro(jan, filtro):
    jan.radios_de_filtro[filtro].setChecked(True)


def _no_limpar(janela, pasta):
    from core import automatico as A

    janela.abrir_livro(str(_pdf(pasta)))
    janela.estado_do_automatico.marcadas = {A.LIMPAR}
    return janela.abrir_o_automatico("limpar")


def test_so_as_letras_so_aparece_com_o_preto_e_branco_no_livro(janela, pasta):
    jan = _no_limpar(janela, pasta)
    estado = janela.estado_do_automatico
    e = jan.escolhas_misto
    _escolher_no_livro(jan, PRETO_E_BRANCO)
    assert not e.isHidden()
    e.caixa.setChecked(True)
    assert not jan.cx_decoracao_pb.isEnabled()
    for filtro in (ORIGINAL, MELHORAR, MAGICO_PRO):
        _escolher_no_livro(jan, filtro)
        assert e.isHidden(), f"'So as letras' a vista com {filtro}"
        # a caixinha das molduras volta a valer (o Misto nao vale fora do P&B)
        assert jan.cx_decoracao_pb.isEnabled()
        assert estado.opcoes["misto_so_as_letras"] is True, "esconder nao esquece a escolha"
    _escolher_no_livro(jan, PRETO_E_BRANCO)
    assert not e.isHidden() and e.caixa.isChecked() and not e.painel.isHidden()
    assert not jan.cx_decoracao_pb.isEnabled()
    janela._fechar_a_janela_do_automatico()


def test_o_resumo_da_tela_diz_o_que_o_so_as_letras_faz(janela, pasta):
    jan = _no_limpar(janela, pasta)
    _escolher_no_livro(jan, PRETO_E_BRANCO)
    assert "deixar tudo em preto e branco" in jan.frase.text()
    jan.escolhas_misto.caixa.setChecked(True)
    texto = jan.frase.text()
    assert "deixar tudo em preto e branco" not in texto
    assert "só as letras em preto e branco" in texto
    assert "gravuras, fotos, molduras e iluminuras ficam como no original" in texto
    jan.escolhas_misto.caixa.setChecked(False)
    assert "deixar tudo em preto e branco" in jan.frase.text()
    janela._fechar_a_janela_do_automatico()


def _resumo(**campos) -> str:
    projeto = Projeto(caminho_entrada="x.pdf", filtro_padrao=PRETO_E_BRANCO,
                      dividir_folhas=False, endireitar=False, cortar_bordas=False,
                      montar_cadernos=False, **campos)
    return pipeline.resumo_em_portugues(projeto, 10)


def test_resumo_em_portugues_com_so_as_letras():
    sem = _resumo()
    assert sem == "Vou deixar tudo em preto e branco e separar as gravuras do texto."
    a = _resumo(misto_so_as_letras=True)
    assert a == ("Vou deixar só as letras em preto e branco (gravuras, fotos, molduras "
                 "e iluminuras ficam como no original; fora do texto, só fica a tinta "
                 "escura).")
    b = _resumo(misto_so_as_letras=True, misto_fora_do_texto=misto.FORA_TUDO)
    assert b.startswith("Vou deixar tudo em preto e branco menos gravuras, fotos")
    c = _resumo(misto_so_as_letras=True, misto_fora_do_texto=misto.FORA_APAGAR)
    assert "só o texto que eu achar" in c and "o resto vai a branco" in c
    sem_gravuras = _resumo(misto_so_as_letras=True, gravura_forma="desligada")
    assert "as gravuras que você marcar à mão ficam como no original" in sem_gravuras
    assert "não procurar gravuras e fotos" in sem_gravuras
    for frase in (a, b, c, sem_gravuras):
        for jargao in ("ocr", "misto", "máscara", "binari", "docTR"):
            assert jargao not in frase.lower(), jargao


def test_resumo_fora_do_preto_e_branco_nao_fala_das_letras():
    projeto = Projeto(caminho_entrada="x.pdf", filtro_padrao=MELHORAR,
                      misto_so_as_letras=True, dividir_folhas=False, endireitar=False,
                      cortar_bordas=False, montar_cadernos=False)
    assert pipeline.resumo_em_portugues(projeto, 10) == (
        "Vou deixar tudo em melhorar e separar as gravuras do texto.")
