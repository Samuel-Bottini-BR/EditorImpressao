"""Motor da prévia, segunda parte: os lugares 6 a 15 mostram a página do PDF (D-1041, D-1045, D-1048, D-1053, D-1077;
plano em relatorios/motor-da-previa-2026-12-12/plano.md, "Segunda parte"; ordem em
relatorios/motor-da-previa-parte2-2026-12-15/ORDEM.md).

O BUG (Samuel, 11/12/2026): "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando
aplicamos as mudanças nas pagina". A primeira parte ligou a página grande ao motor (a função única que faz o PDF,
core/pipeline._desenhar_a_pagina, na resolução do PDF, só diminuída para mostrar). Os lugares 6 a 15 da lista
relatorios/motor-da-previa-2026-12-12/lugares-com-previa.md ainda desenhavam por conta própria, numa resolução
menor ou com uma conta mais simples, e às vezes prometiam uma página e entregavam outra:

  6  os quatro cartões da ferramenta Filtro                (a amostra a 70 por polegada, com a conta simples)
  7  as figurinhas do painel "Filtro da página"            (as mesmas do 6)
  8  "Filtros em tela cheia": a página grande e os cartões da fila, também com o que se mexe ali (150)
  9  "Ver de perto"                                        (220)
  10 o "comparar" do "Ver de perto"                        (a conta simples)
  11 o depois do Automático                                (180)
  12 a tela cheia do Automático                            (a mesma do 11)
  13 o "comparar" da tela cheia do Automático: a página como está no livro e o depois (180)
  14 o caderno da última etapa do Automático               (180)
  15 o caderno em tela cheia                               (a mesma do 14)

COMO CADA TESTE FAZ: tira a imagem do lugar como a tela a recebe e, depois, faz o que o Kaique faria para ter o PDF
(escolhe aquele filtro, ou clica em "Usar", ou roda o Automático) e gera o PDF de verdade (core/pipeline.processar).
A imagem do lugar tem de ser a página do PDF reduzida ao tamanho dela (_conferir). No código de partida (`62d3f5cc`)
cada teste falha dizendo o lugar, o filtro e a diferença; depois do conserto, passa.

COMO SE COMPARA (_conferir): a página do PDF é reduzida ao tamanho da imagem do lugar (cv2.resize com INTER_AREA, a
conta de core/motor_da_pagina.diminuir), e as duas têm de ser iguais ponto por ponto (EXATA: nenhum tom de diferença).
Isso cobra também que a tela reduza a página UMA vez só, como o plano manda ("diminuir é o último passo"): reduzida
duas vezes (o lugar e depois um cartão), a mesma página do PDF já sai até 4 tons diferente em média (medido em
15/12/2026 neste livro, a 70 por polegada e depois a 260 pontos de altura), e o teste não separaria isso da conta
simples. Quando a tela junta várias imagens (cartões, os dois lados do "comparar", frente e verso), o teste mede todas
e diz cada uma que não bate.

O LIVRO é o das caixinhas (tests/test_decisoes_motor_da_previa.py): uma página só, com iluminura a pena, foto, letra
preta, letra vermelha e letra clara numa faixa escura, luz desigual e grão. As páginas de verdade (as da ordem: Palatino
66 e 67, Siebmacher 9, Marial 7, Escola 35, Graduale 221) não estão no git: são conferidas pelo programa da prova, em
relatorios/motor-da-previa-parte2-2026-12-15/parte2/.

Arriscado: afrouxar EXATA sem medir (o teste deixa de pegar a conta simples); comparar com um desenho feito
pelo próprio teste em vez do PDF de verdade (o teste passaria a conferir a tela contra ela mesma).
"""

from __future__ import annotations

import copy
import time

import cv2
import numpy as np
import pytest

pytest.importorskip("PySide6")

from PySide6.QtCore import QCoreApplication  # noqa: E402

from core import automatico as A  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, NOMES_AMIGAVEIS, ORIGINAL, PRETO_E_BRANCO  # noqa: E402
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401, E402 - fixtures
from tests.test_decisoes_motor_da_previa import (  # noqa: F401, E402 - fixtures e ajudas
    CLARO_NO_ESCURO, _caixinhas_a_vista, _escolher_o_filtro, livro_das_caixinhas, tela)
from tests.test_motor_da_previa import _paginas_do_pdf, pdf  # noqa: F401, E402 - ajuda e fixture
from tests.test_motor_da_previa_na_tela import _numpy  # noqa: E402

FILTROS = [PRETO_E_BRANCO, MELHORAR, MAGICO_PRO]
LIMITE_S = 180.0
DIFERENTE = 48                 # tons (de 255): acima disto o ponto conta como "bem diferente"

# (fração dos pontos bem diferentes, diferença média em tons) que ainda passa: nenhuma
EXATA = (0.0, 0.0)


# --- as ajudas ------------------------------------------------------------------------------------------------

@pytest.fixture(autouse=True)
def _contas_do_automatico_acabam():
    """Nenhuma conta do Automático (página da direita, caderno) fica rodando depois do teste."""
    yield
    from ui.automatico import _guardiao

    for tarefa in list(_guardiao().tarefas):
        tarefa.wait(60000)


def _bgr(img: np.ndarray) -> np.ndarray:
    return img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


def _medir(da_tela: np.ndarray, do_pdf: np.ndarray) -> tuple[float, float]:
    """(fração dos pontos com mais de DIFERENTE tons de diferença, diferença média em tons) entre a imagem do lugar e a
    página do PDF reduzida ao tamanho dela."""
    da_tela = _bgr(da_tela)
    reduzida = _bgr(cv2.resize(do_pdf, (da_tela.shape[1], da_tela.shape[0]), interpolation=cv2.INTER_AREA))
    diferenca = np.abs(da_tela.astype(np.int16) - reduzida.astype(np.int16))
    return float((diferenca.max(axis=2) > DIFERENTE).mean()), float(diferenca.mean())


def _diferenca(lugar: str, filtro: str, da_tela, do_pdf: np.ndarray, limite=EXATA) -> str | None:
    """None se a imagem do lugar é a página do PDF; senão a frase que diz o lugar, a página, o filtro e a diferença."""
    nome = f"{lugar}, página 1, {NOMES_AMIGAVEIS[filtro]}"
    if da_tela is None:
        return f"{nome}: a imagem não chegou"
    fora, media = _medir(da_tela, do_pdf)
    if fora <= limite[0] and media <= limite[1]:
        return None
    return (f"{nome}: a tela não é a página do PDF ({100 * fora:.2f}% dos pontos com mais de {DIFERENTE} tons de "
            f"diferença; diferença média de {media:.2f} tons em 255)")


def _conferir(*comparacoes) -> None:
    """Cada (lugar, filtro, imagem do lugar, página do PDF) tem de bater; reprova dizendo todas as que não batem."""
    erros = [e for e in (_diferenca(*c) for c in comparacoes) if e]
    assert not erros, "\n".join(erros)


def _parado(tela) -> bool:
    """Nada sendo desenhado pela tela de conferir (nem os cartões, nem as páginas adiantadas)."""
    previas = tela.previas
    cartoes = getattr(previas, "_pool_cartoes", None)
    return (not previas._pedidas and previas._pool.activeThreadCount() == 0
            and (cartoes is None or cartoes.activeThreadCount() == 0))


def _esperar(condicao, motivo: str, segundos: float = LIMITE_S) -> None:
    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        if condicao():
            return
        time.sleep(0.005)
    raise AssertionError(f"não chegou a tempo: {motivo}")


def _assentar(tela, condicao=lambda: True, motivo: str = "a tela parar") -> None:
    """Até `condicao` valer com nada mais sendo desenhado, por algumas voltas seguidas."""
    calma = 0

    def calmo():
        nonlocal calma
        calma = calma + 1 if (_parado(tela) and condicao()) else 0
        return calma > 8
    _esperar(calmo, motivo)


def _pdf_da_pagina(projeto, tmp_path, monkeypatch, nome: str) -> np.ndarray:
    """A página 1 como o PDF a grava (core/pipeline.processar, numa cópia do livro)."""
    return _paginas_do_pdf(projeto, tmp_path / f"{nome}.pdf", monkeypatch)[0]


def _escolher_e_gerar_o_pdf(tela, tmp_path, monkeypatch, filtro: str) -> np.ndarray:
    """O que o Kaique faz depois de olhar: escolhe o filtro (clique na figurinha do painel) e gera o PDF."""
    _escolher_o_filtro(tela, filtro)
    _assentar(tela)
    return _pdf_da_pagina(tela.projeto, tmp_path, monkeypatch, f"escolhido-{filtro}")


def _com_a_caixinha(tela, caixinha) -> None:
    """A página no Melhorar, escolhido no painel, e a caixinha clicada (ou nenhuma)."""
    _escolher_o_filtro(tela, MELHORAR)
    _assentar(tela)
    if caixinha is not None:
        _caixinhas_a_vista(tela)[caixinha].click()
        _assentar(tela)


# --- 6 e 7: os cartões da ferramenta Filtro e as figurinhas do painel ---------------------------------------------

@pytest.mark.parametrize("caixinha", [None, CLARO_NO_ESCURO])
def test_tem_que_barrar_lugar_6_os_quatro_cartoes_do_filtro_sao_a_pagina_do_pdf(tela, tmp_path, monkeypatch, caixinha):
    """Lugar 6: a ferramenta Filtro, os quatro cartões. Cada cartão é a página como sai no PDF com aquele filtro (com a
    caixinha da página, quando há). Falha no código de partida: os outros cartões eram a amostra a 70 por polegada com a
    conta simples (core/pipeline.filtro_com_as_caixinhas)."""
    from ui.widgets.trilha_agrupada import FERRAMENTA_FILTROS

    _com_a_caixinha(tela, caixinha)
    tela.escolher_ferramenta(FERRAMENTA_FILTROS)
    _assentar(tela, lambda: tela.cartoes and all(c.ultima_amostra is not None for c in tela.cartoes.values()),
              "os quatro cartões")
    cartoes = {filtro: cartao.ultima_amostra.copy() for filtro, cartao in tela.cartoes.items()}
    assert set(cartoes) == {ORIGINAL, *FILTROS}
    lugar = f"lugar 6, o cartão da ferramenta Filtro{', com ' + caixinha if caixinha else ''}"
    _conferir(*[(lugar, filtro, img, _escolher_e_gerar_o_pdf(tela, tmp_path, monkeypatch, filtro))
                for filtro, img in cartoes.items()])


def test_tem_que_barrar_lugar_7_as_figurinhas_do_painel_filtro_da_pagina_sao_a_pagina_do_pdf(tela, tmp_path,
                                                                                            monkeypatch):
    """Lugar 7: as figurinhas do painel "Filtro da página" (com a ferramenta Zoom). Cada uma é a página como sai no PDF
    com aquele filtro. Falha no código de partida: eram as mesmas amostras simples dos cartões."""
    _com_a_caixinha(tela, None)
    figurinhas = tela.paineis.filtro_da_pagina.cartoes
    _assentar(tela, lambda: figurinhas and all(f.desenho.pixmap is not None for f in figurinhas.values()),
              "as figurinhas do painel")
    imagens = {filtro: _numpy(f.desenho.pixmap) for filtro, f in figurinhas.items()}
    assert set(imagens) == {ORIGINAL, *FILTROS}
    _conferir(*[("lugar 7, a figurinha do painel \"Filtro da página\"", filtro, img,
                 _escolher_e_gerar_o_pdf(tela, tmp_path, monkeypatch, filtro)) for filtro, img in imagens.items()])


# --- 8: os filtros em tela cheia ------------------------------------------------------------------------------------

@pytest.mark.parametrize("filtro", FILTROS)
def test_tem_que_barrar_lugar_8_os_filtros_em_tela_cheia_sao_a_pagina_do_pdf(tela, janela, tmp_path, monkeypatch,
                                                                            filtro):
    """Lugar 8: "Filtros em tela cheia", com um filtro escolhido ali: a página grande e o cartão dele na fila, à
    esquerda. São a página como sai no PDF depois de "Usar" (aqui, escolhida no painel: o mesmo filtro). Falha no
    código de partida: eram desenhadas a 150 por polegada."""
    from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia

    _com_a_caixinha(tela, None)
    cheia = FiltrosEmTelaCheia(tela, parent=janela)
    try:
        cheia.escolher(filtro)
        _assentar(tela, lambda: cheia._imagem(filtro) is not None, "a página grande da tela cheia")
        cheia.atualizar()
        grande = _numpy(cheia.vista.depois)
        da_fila = _numpy(cheia.cartoes[filtro].desenho.pixmap)
    finally:
        cheia.reject()
    do_pdf = _escolher_e_gerar_o_pdf(tela, tmp_path, monkeypatch, filtro)
    _conferir(("lugar 8, a página grande dos filtros em tela cheia", filtro, grande, do_pdf),
              ("lugar 8, o cartão da fila dos filtros em tela cheia", filtro, da_fila, do_pdf))


def test_tem_que_barrar_lugar_8_com_o_ajuste_e_a_caixinha_mexidos_na_tela_cheia_e_a_pagina_do_pdf(
        tela, janela, tmp_path, monkeypatch):
    """Lugar 8, com o que se mexe na tela cheia antes de "Usar": o Preto e branco com a "Força do preto" em 80 e a
    "Letra clara em fundo escuro" marcada. A página grande que se vê ali é a que o PDF traz depois de "Usar". Falha no
    código de partida: a cópia mexida era desenhada a 150 por polegada."""
    from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia

    _com_a_caixinha(tela, None)
    cheia = FiltrosEmTelaCheia(tela, parent=janela)
    cheia.escolher(PRETO_E_BRANCO)
    cheia._ajuste_mudou(80)
    cheia.caixas["claro_no_escuro"].setChecked(True)
    assert cheia.ajustes and cheia.opcoes, "nada ficou mexido na tela cheia"
    _assentar(tela, lambda: cheia._imagem(PRETO_E_BRANCO) is not None and cheia._pool.activeThreadCount() == 0,
              "a página mexida na tela cheia")
    cheia.atualizar()
    grande = _numpy(cheia.vista.depois)
    cheia.usar()                                     # grava o filtro, o ajuste e a caixinha na página, e fecha
    _assentar(tela)
    pagina = tela.projeto.paginas[0]
    assert pagina.filtro == PRETO_E_BRANCO and pagina.forca_preto == 80 and pagina.claro_no_escuro
    do_pdf = _pdf_da_pagina(tela.projeto, tmp_path, monkeypatch, "usado")
    _conferir(("lugar 8, a página grande dos filtros em tela cheia, com a força do preto e a caixinha mexidas ali",
               PRETO_E_BRANCO, grande, do_pdf))


# --- 9 e 10: o "Ver de perto" e o "comparar" dele --------------------------------------------------------------------

@pytest.mark.parametrize("filtro", FILTROS)
def test_tem_que_barrar_lugar_9_o_ver_de_perto_e_a_pagina_do_pdf(tela, janela, tmp_path, monkeypatch, filtro):
    """Lugar 9: o "Ver de perto" (clicar na página, ou num cartão). Mostra a página como sai no PDF. Falha no código
    de partida: era desenhada a 220 por polegada."""
    from ui.tela_ampliada import TelaAmpliada

    _escolher_o_filtro(tela, filtro)
    _assentar(tela)
    perto = TelaAmpliada(tela, parent=janela)
    try:
        _assentar(tela, lambda: perto.vista._pixmap is not None and not perto.vista.carregando, "o Ver de perto")
        perto.atualizar()
        img = _numpy(perto.vista._pixmap)
    finally:
        perto.close()
    do_pdf = _pdf_da_pagina(tela.projeto, tmp_path, monkeypatch, "pagina")
    _conferir(("lugar 9, o Ver de perto", filtro, img, do_pdf))


@pytest.mark.parametrize("outro", [ORIGINAL, PRETO_E_BRANCO, MAGICO_PRO])
def test_tem_que_barrar_lugar_10_o_comparar_do_ver_de_perto_e_a_pagina_do_pdf(tela, janela, tmp_path, monkeypatch,
                                                                             outro):
    """Lugar 10: o "comparar" do "Ver de perto", com a página no Melhorar e o outro filtro escolhido na lista. A tela
    da direita é a página como sai no PDF com o outro filtro. Falha no código de partida: era a conta simples sobre a
    página sem filtro (core/pipeline.filtro_com_as_caixinhas)."""
    from ui.tela_ampliada import TelaAmpliada

    _com_a_caixinha(tela, None)
    perto = TelaAmpliada(tela, parent=janela)
    try:
        perto.botao_comparar.setChecked(True)
        perto._alternar_comparar()
        perto.combo_comparar.setCurrentIndex(perto.ordem_dos_filtros.index(outro))
        _assentar(tela, lambda: perto.vista_b._pixmap is not None and not perto.vista_b.carregando
                  and perto._imagem_do_outro_filtro() is not None, "o comparar do Ver de perto")
        perto.atualizar()
        img = _numpy(perto.vista_b._pixmap)
    finally:
        perto.close()
    do_pdf = _escolher_e_gerar_o_pdf(tela, tmp_path, monkeypatch, outro)
    _conferir(("lugar 10, o comparar do Ver de perto", outro, img, do_pdf))


# --- 11 a 13: o Automático -------------------------------------------------------------------------------------------

def _automatico_limpando(janela, tela, filtro: str):
    """A janela grande do Automático aberta na etapa "Limpar a folha", com ela marcada e o `filtro` escolhido (o que
    o Kaique faz), e o depois já calculado. Devolve (a janela grande, a página da direita)."""
    from PySide6.QtCore import Qt

    _assentar(tela)
    grande = janela.abrir_o_automatico(A.LIMPAR)
    assert grande is not None
    for etapa in A.ETAPAS:
        item = grande.lista.item_da_etapa(etapa)
        querida = Qt.Checked if etapa == A.LIMPAR else Qt.Unchecked
        if item.checkState() != querida:
            item.setCheckState(querida)
    grande.radios_de_filtro[filtro].click()
    painel = grande.antes_e_depois
    _esperar_o_automatico(painel)
    return grande, painel


def _esperar_o_automatico(painel) -> None:
    calma = 0

    def calmo():
        nonlocal calma
        calma = calma + 1 if not painel.calculando() else 0
        return calma > 8
    _esperar(calmo, "a conta da página da direita do Automático")


def _rodar_e_gerar_o_pdf(janela, tela, tmp_path, monkeypatch) -> np.ndarray:
    """Fecha a janela grande, roda o Automático de verdade (o "Rodar", com as mesmas escolhas) e gera o PDF."""
    janela._fechar_a_janela_do_automatico()
    assert janela.rodar_o_automatico(esperar=True, perguntar=False)
    _assentar(tela)
    return _pdf_da_pagina(janela.projeto, tmp_path, monkeypatch, "depois-do-automatico")


@pytest.mark.parametrize("filtro", FILTROS)
def test_tem_que_barrar_lugar_11_o_depois_do_automatico_e_a_pagina_do_pdf(tela, janela, tmp_path, monkeypatch,
                                                                         filtro):
    """Lugar 11: a página da direita da janela do Automático, o lado do depois. É a página que o PDF traz depois de
    rodar o Automático com as mesmas escolhas. Falha no código de partida: era desenhada a 180 por polegada."""
    _grande, painel = _automatico_limpando(janela, tela, filtro)
    depois = painel._depois[1].copy()
    do_pdf = _rodar_e_gerar_o_pdf(janela, tela, tmp_path, monkeypatch)
    _conferir(("lugar 11, o depois do Automático", filtro, depois, do_pdf))


@pytest.mark.parametrize("filtro", FILTROS)
def test_tem_que_barrar_lugar_12_a_tela_cheia_do_automatico_e_a_pagina_do_pdf(tela, janela, tmp_path, monkeypatch,
                                                                             filtro):
    """Lugar 12: o "tela cheia" da página da direita do Automático (o depois, grande). Falha no código de partida: a
    mesma imagem do lugar 11, a 180 por polegada."""
    _grande, painel = _automatico_limpando(janela, tela, filtro)
    painel.abrir_em_tela_cheia()
    _esperar_o_automatico(painel)
    cheia = painel.tela_cheia
    assert cheia is not None
    depois = cheia.visor._crus[1].copy()
    cheia.reject()
    do_pdf = _rodar_e_gerar_o_pdf(janela, tela, tmp_path, monkeypatch)
    _conferir(("lugar 12, a tela cheia do Automático", filtro, depois, do_pdf))


@pytest.mark.parametrize("filtro", FILTROS)
def test_tem_que_barrar_lugar_13_o_comparar_da_tela_cheia_do_automatico_e_o_pdf(tela, janela, tmp_path, monkeypatch,
                                                                                filtro):
    """Lugar 13: o "comparar" da tela cheia do Automático. À esquerda, a página como está no livro (o PDF de antes de
    rodar); à direita, o depois (o PDF de depois de rodar). Falha no código de partida: as duas eram desenhadas a 180
    por polegada."""
    como_esta = _pdf_da_pagina(tela.projeto, tmp_path, monkeypatch, "como-esta")
    filtro_como_esta = tela.projeto.paginas[0].filtro
    _grande, painel = _automatico_limpando(janela, tela, filtro)
    painel.abrir_em_tela_cheia()
    cheia = painel.tela_cheia
    cheia.botao_comparar.setChecked(True)
    cheia._alternar_comparar()
    _esperar_o_automatico(painel)
    _esperar(lambda: cheia.vista_a._pixmap is not None and cheia.vista_b._pixmap is not None
             and not cheia.vista_a.carregando and not cheia.vista_b.carregando, "as duas telas do comparar")
    do_livro, depois = _numpy(cheia.vista_a._pixmap), _numpy(cheia.vista_b._pixmap)
    cheia.reject()
    do_pdf = _rodar_e_gerar_o_pdf(janela, tela, tmp_path, monkeypatch)
    _conferir(("lugar 13, o comparar do Automático, a página como está no livro", filtro_como_esta, do_livro,
               como_esta),
              ("lugar 13, o comparar do Automático, o depois", filtro, depois, do_pdf))


# --- 14 e 15: o caderno ----------------------------------------------------------------------------------------------

def _caderno(janela, tela, filtro: str):
    """A janela do Automático com "Limpar a folha" (no `filtro`) e "Montar cadernos" marcadas, na etapa 7 aberta (o
    lado direito mostra a folha do caderno). Devolve (o lado direito das folhas, a folha à vista: (frente, verso))."""
    grande, _painel = _automatico_limpando(janela, tela, filtro)
    item = grande.lista.item_da_etapa(A.CADERNOS)
    from PySide6.QtCore import Qt

    item.setCheckState(Qt.Checked)
    grande.painel_de_opcoes.lista.setCurrentItem(grande.painel_de_opcoes.lista.item_da_etapa(A.CADERNOS))
    folhas = grande.folhas_do_caderno
    calma = 0

    def pronta():
        nonlocal calma
        calma = calma + 1 if (not folhas.calculando() and folhas.faces() is not None) else 0
        return calma > 8
    _esperar(pronta, "a folha do caderno")
    return folhas, folhas.folhas()[folhas.posicao]


def _folha_do_pdf(janela, tela, tmp_path, monkeypatch, folha) -> tuple:
    """A frente e o verso da folha montados com as páginas do PDF depois de rodar o Automático, cada página reduzida
    como a tela a mostra (core/motor_da_pagina.diminuir, à resolução do caderno), pelo encaixe do programa
    (core/cadernos.montar_a_folha, o de impor_pdf)."""
    from core.cadernos import montar_a_folha
    from core.motor_da_pagina import diminuir
    from ui.widgets.folhas_do_caderno import DPI_DA_FOLHA

    janela._fechar_a_janela_do_automatico()
    assert janela.rodar_o_automatico(esperar=True, perguntar=False)
    _assentar(tela)
    copia = copy.deepcopy(janela.projeto)
    copia.montar_cadernos = False                     # as páginas, na ordem do PDF, antes de virarem cadernos
    paginas = _paginas_do_pdf(copia, tmp_path / "paginas.pdf", monkeypatch)
    dpi = copia.qualidade_dpi
    posicoes = [p for lado in folha for p in (lado.esquerda, lado.direita) if p is not None and p < len(paginas)]
    return montar_a_folha(folha[0], folha[1], {p: diminuir(paginas[p], dpi, DPI_DA_FOLHA) for p in posicoes})


@pytest.mark.parametrize("filtro", FILTROS)
def test_tem_que_barrar_lugar_14_o_caderno_do_automatico_e_feito_das_paginas_do_pdf(tela, janela, tmp_path,
                                                                                   monkeypatch, filtro):
    """Lugar 14: a folha do caderno (frente e verso) na etapa 7 do Automático é feita das páginas que o PDF traz
    depois de rodar. Falha no código de partida: cada página era desenhada a 180 por polegada."""
    folhas, folha = _caderno(janela, tela, filtro)
    frente, verso = (f.copy() for f in folhas.faces())
    do_pdf = _folha_do_pdf(janela, tela, tmp_path, monkeypatch, folha)
    _conferir(("lugar 14, o caderno do Automático, a frente", filtro, frente, do_pdf[0]),
              ("lugar 14, o caderno do Automático, o verso", filtro, verso, do_pdf[1]))


@pytest.mark.parametrize("filtro", FILTROS)
def test_tem_que_barrar_lugar_15_o_caderno_em_tela_cheia_e_feito_das_paginas_do_pdf(tela, janela, tmp_path,
                                                                                   monkeypatch, filtro):
    """Lugar 15: o caderno em tela cheia. A frente que ela mostra é a folha feita das páginas do PDF, no tamanho em
    que a tela cheia a põe (a redução do próprio Qt, a mesma da tela). Falha no código de partida: a folha vinha das
    páginas desenhadas a 180 por polegada."""
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QPixmap

    from ui.widgets.visualizador import numpy_para_qimage

    folhas, folha = _caderno(janela, tela, filtro)
    folhas.abrir_em_tela_cheia()
    grande = folhas.tela_grande
    QCoreApplication.processEvents()
    grande.acertar()
    mostrada = _numpy(grande.imagens["frente"].pixmap())
    grande.reject()
    frente_do_pdf = _folha_do_pdf(janela, tela, tmp_path, monkeypatch, folha)[0]
    esperada = _numpy(QPixmap.fromImage(numpy_para_qimage(frente_do_pdf)).scaled(
        mostrada.shape[1], mostrada.shape[0], Qt.KeepAspectRatio, Qt.SmoothTransformation))
    _conferir(("lugar 15, o caderno em tela cheia, a frente", filtro, mostrada, esperada))


# --- o conserto achado ao medir: a imagem da página da vez não sai da memória ao chegar ------------------------------

def test_tem_que_barrar_a_pagina_da_vez_com_outro_filtro_nao_sai_da_memoria_ao_chegar(app, pdf, monkeypatch):  # noqa: F811
    """Bug achado em 15/12/2026, ao medir o "antes" desta parte (Graduale 221, "Filtros em tela cheia" aberta): o
    programa ficou desenhando a mesma página sem parar. Causa (ui/tarefas.GerenciadorPrevias._enxugar): acima do limite de
    memória, só a página grande da vez ficava; numa página muito grande, ela, a de tamanho real e os guardados já passam do
    limite, e a página com outro filtro saía da memória logo que chegava; a tela a pedia de novo, e de novo. Aqui o limite
    é posto em 1 MB (o mesmo que uma página enorme): a imagem que chega tem de ficar, e não pode ser pedida de novo. Falha
    no código de partida (`62d3f5cc`)."""
    import ui.tarefas as T
    from tests.test_motor_da_previa import _projeto
    from ui.tarefas import GerenciadorPrevias

    monkeypatch.setattr(T, "LIMITE_DE_MEMORIA_MB", 1)
    projeto = _projeto(pdf, MELHORAR)
    previas = GerenciadorPrevias(pdf, projeto)
    desenhos = []
    comecar = previas._comecar
    previas._comecar = lambda pedido: (desenhos.append((pedido.tipo, pedido.dpi, pedido.filtro)), comecar(pedido))[1]
    chegaram = []
    previas.pronta.connect(lambda chave, img: chegaram.append(chave))
    try:
        previas.olhar(0)
        previas.pegar(0, previas.dpi_da_tela)
        _esperar(lambda: previas.ja_pronta(0, previas.dpi_da_tela) is not None, "a página grande")
        assert previas.pegar_com_filtro(0, 150, PRETO_E_BRANCO) is None
        _esperar(lambda: previas.chave_com_filtro(0, 150, PRETO_E_BRANCO) in chegaram, "a página no Preto e branco")
        antes = len(desenhos)
        assert previas.pegar_com_filtro(0, 150, PRETO_E_BRANCO) is not None, (
            "a página da vez no Preto e branco saiu da memória logo que chegou (a tela a pediria de novo, sem parar)")
        assert len(desenhos) == antes, f"a página foi pedida de novo: {desenhos[antes:]}"
        assert previas.ja_pronta(0, previas.dpi_da_tela) is not None, "a página grande da vez saiu da memória"
    finally:
        previas.parar()


# --- os dois caminhos do desenho: a fila da tela e desenhar_para_mostrar ---------------------------------------------

def test_a_fila_da_tela_e_desenhar_para_mostrar_dao_a_mesma_imagem(app, pdf):  # noqa: F811
    """A fila da tela (ui/tarefas._TarefaPrevia, pedida por GerenciadorPrevias.pegar e pegar_com_filtro) chama o desenho
    e a redução com os nomes do arquivo dela, em vez de chamar core/pipeline.desenhar_para_mostrar (a ordem de
    21/12/2026, "Todas as cópias conhecidas": testes antigos trocam o desenho por esses nomes, então fica como está). Este
    teste cobra que os dois caminhos dão a MESMA imagem, ponto por ponto: a página como está (a página grande) e a página
    com outro filtro (os cartões, a tela cheia, o "comparar"), em duas resoluções de tela. Se um dos dois mudar a conta
    (desenhar noutra resolução, diminuir duas vezes, outra cópia da página), este teste acusa.

    Como: primeiro a fila desenha e põe na página de verdade o que o desenho anotou (a geometria, a marcação); depois o
    teste desenha numa cópia do livro assim, por desenhar_para_mostrar, e compara."""
    from core.pdf_io import abrir_pdf
    from core.pipeline import desenhar_para_mostrar
    from tests.test_motor_da_previa import _projeto
    from ui.tarefas import GerenciadorPrevias

    projeto = _projeto(pdf, MELHORAR)
    previas = GerenciadorPrevias(pdf, projeto)
    pedidos = [(None, previas.dpi_da_tela), (PRETO_E_BRANCO, 150), (MAGICO_PRO, 70), (ORIGINAL, 110)]
    da_fila = {}
    try:
        previas.olhar(0)
        for filtro, dpi in pedidos:
            if filtro is None:
                pegar = (lambda d=dpi: previas.pegar(0, d))
            else:
                pegar = (lambda f=filtro, d=dpi: previas.pegar_com_filtro(0, d, f))
            _esperar(lambda p=pegar: p() is not None, f"a fila: {filtro or 'a página como está'} a {dpi}")
            da_fila[(filtro, dpi)] = pegar().copy()
    finally:
        previas.parar()
    copia = copy.deepcopy(projeto)
    doc = abrir_pdf(pdf)
    try:
        erros = []
        for (filtro, dpi), img in da_fila.items():
            direto, _ = desenhar_para_mostrar(doc, copia, copia.paginas[0], dpi, filtro)
            nome = NOMES_AMIGAVEIS[filtro] if filtro else "a página como está"
            if img.shape != direto.shape or not np.array_equal(img, direto):
                erros.append(f"{nome} a {dpi}: a fila deu outra imagem que desenhar_para_mostrar "
                             f"({img.shape} e {direto.shape})")
    finally:
        doc.close()
    assert not erros, "\n".join(erros)


# --- o antes e o depois do Automático quando nada muda a página (D-1082) -----------------------------------------------

# O antes do Automático é a folha crua aberta a 180 por polegada (core/automatico.antes_da_pagina, fica como está: D-1082,
# Samuel 20/12/2026, "a"); o depois é a página do PDF diminuída a 180 (o motor). Quando nada muda a página (nenhuma etapa
# marcada, ou "Limpar a folha" no Original), os dois são a mesma página A OLHO, mas não ponto por ponto. O limite é a
# maior diferença média medida nas seis páginas de teste da ordem, com o livro aberto como o programa abre (21/12/2026,
# relatorios/motor-da-previa-parte2-retomada-2026-12-21/parte2/antes-e-depois-sem-etapa.json, programa
# medir_antes_e_depois.py ao lado): 3,36 tons no Palatino 66 (Escola 35: 1,29; Siebmacher 9: 1,39; Graduale 221: 1,75;
# Palatino 67: 2,48; Marial 7: 2,72), com 0,64 de folga. Os três defeitos que ele tem de barrar, medidos nas mesmas
# páginas, ficam muito acima: o depois no Preto e branco (43 a 67 tons), cortado 5% (28 a 40) e de outra página (35 a
# 63). Os dois tamanhos podem diferir em 1 ponto (um é aberto a 180, o outro diminuído a 180); nas seis páginas, não
# diferiram. Arriscado: subir o limite sem medir de novo (pode deixar passar o depois errado).
LIMITE_SEM_ETAPA = 4.0          # tons (de 255), diferença média: 3,36 medido + 0,64 de folga
LIMITE_DO_TAMANHO = 1           # pontos de diferença na altura e na largura


def antes_e_depois_iguais_a_olho(antes: np.ndarray, depois: np.ndarray) -> str | None:
    """None se o depois é o antes a olho (D-1082): os tamanhos diferem no máximo LIMITE_DO_TAMANHO pontos, e a
    diferença média, na parte comum aos dois (as duas imagens começam no mesmo ponto da folha), não passa de
    LIMITE_SEM_ETAPA. Senão, a frase que diz a diferença. A mesma conta do programa de medida da ordem
    (parte2/medir_antes_e_depois.medir)."""
    if antes is None or depois is None:
        return "o antes ou o depois não chegou"
    if (abs(antes.shape[0] - depois.shape[0]) > LIMITE_DO_TAMANHO
            or abs(antes.shape[1] - depois.shape[1]) > LIMITE_DO_TAMANHO):
        return f"tamanhos diferentes: antes {antes.shape[:2]}, depois {depois.shape[:2]}"
    a, d = _bgr(antes), _bgr(depois)
    altura, largura = min(a.shape[0], d.shape[0]), min(a.shape[1], d.shape[1])
    media = float(np.abs(a[:altura, :largura].astype(np.int16) - d[:altura, :largura].astype(np.int16)).mean())
    if media > LIMITE_SEM_ETAPA:
        return f"o depois não é o antes a olho: diferença média de {media:.2f} tons (o limite é {LIMITE_SEM_ETAPA})"
    return None
