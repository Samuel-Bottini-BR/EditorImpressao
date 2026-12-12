"""A página grande na tela de conferir: a do PDF em todas as ferramentas, na régua, no Girar e no zoom (D-1041 a
D-1053, 12/12/2026).

Com a janela de verdade (escondida), o livro de tests/test_motor_da_previa.py e o PDF gerado pelo programa:
  - a página grande de cada ferramenta, do "Duas lado a lado" e do depois do "antes / depois" é a do PDF reduzida;
  - trocar o filtro deixa a página de antes na tela, com a bolinha, até a nova chegar (D-1046);
  - a régua arrastada devagar, sem soltar, muda a página aos poucos, cada imagem a do PDF daquela posição, e a última é a
    da posição final (D-1052); no Histórico, uma ação só;
  - o Girar vira a imagem na hora, sem chamar o filtro, e a que fica é a do PDF (D-1050);
  - o zoom mostra a página em tamanho real, sem chamar o filtro (D-1045);
  - desfazer, refazer e voltar no Histórico não refazem as outras páginas, e a de antes volta na hora (D-1053).
"""

from __future__ import annotations

import copy
import time

import cv2
import numpy as np
import pytest

pytest.importorskip("PySide6")

from PySide6.QtCore import QCoreApplication  # noqa: E402

from core import pipeline as P  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, ORIGINAL, PRETO_E_BRANCO  # noqa: E402
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401, E402 - fixtures
from tests.test_motor_da_previa import _paginas_do_pdf, pdf  # noqa: F401, E402 - fixture e apoio


def _esperar(condicao, motivo: str = "", segundos: float = 90.0) -> None:
    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        if condicao():
            return
        time.sleep(0.005)
    assert condicao(), f"não chegou: {motivo}"


def _parado(tela) -> bool:
    return (not tela.previas._pedidas and tela.previas._pool.activeThreadCount() == 0
            and not getattr(tela.previas, "_medidas_a_espera", None))     # (a fila do código de antes)


def _assentar(tela, motivo: str = "a tela parar") -> None:
    """Nada mais sendo desenhado (nem as páginas adiantadas)."""
    calma = 0

    def calmo():
        nonlocal calma
        calma = calma + 1 if _parado(tela) else 0
        return calma > 8
    _esperar(calmo, motivo)


@pytest.fixture
def filtradas(monkeypatch):
    """Cada vez que o filtro roda numa página: (folha, altura, largura, força)."""
    vistas = []
    de_verdade = P._filtrar

    def espiao(projeto, pagina, img, *a, **k):
        vistas.append((pagina.folha, *img.shape[:2], pagina.forca_preto))
        return de_verdade(projeto, pagina, img, *a, **k)

    monkeypatch.setattr(P, "_filtrar", espiao)
    return vistas


@pytest.fixture
def tela(janela, pdf, tmp_path):  # noqa: F811
    """O livro aberto do zero, na página 1, no Melhorar escolhido à mão."""
    livro = tmp_path / "livro.pdf"
    livro.write_bytes(open(pdf, "rb").read())
    janela.abrir_livro(str(livro))
    janela.show()
    janela.move(-3000, -3000)
    t = janela.tela_conferir
    _esperar(lambda: t.previas is not None and t.previas.ja_pronta(0, t._dpi_atual) is not None, "a página 1")
    t._escolher_filtro(MELHORAR)
    _assentar(t)
    return t


def _do_pdf(tela, tmp_path, monkeypatch, indice: int = 0) -> np.ndarray:
    return _paginas_do_pdf(tela.projeto, tmp_path / "prova.pdf", monkeypatch)[indice]


def _igual_reduzida(da_tela: np.ndarray, do_pdf: np.ndarray) -> bool:
    cor = (lambda a: a if a.ndim == 3 else cv2.cvtColor(a, cv2.COLOR_GRAY2BGR))
    reduzida = cv2.resize(do_pdf, (da_tela.shape[1], da_tela.shape[0]), interpolation=cv2.INTER_AREA)
    return np.array_equal(cor(da_tela), cor(reduzida))


def _numpy(pixmap) -> np.ndarray:
    """O que está posto numa peça (QPixmap), como imagem BGR."""
    from PySide6.QtGui import QImage

    img = pixmap.toImage().convertToFormat(QImage.Format_RGB888)
    dados = np.frombuffer(img.constBits(), np.uint8).reshape(img.height(), img.bytesPerLine())
    return cv2.cvtColor(dados[:, :3 * img.width()].reshape(img.height(), img.width(), 3), cv2.COLOR_RGB2BGR)


# --- em todas as ferramentas --------------------------------------------------------------------------

@pytest.mark.parametrize("filtro", [PRETO_E_BRANCO, MELHORAR, MAGICO_PRO])
def test_tem_que_barrar_d1041_a_pagina_grande_e_a_do_pdf_em_todas_as_ferramentas(tela, tmp_path, monkeypatch, filtro):
    """Marcar/Mão, Endireitar, Mover, "Duas lado a lado" e o depois do "antes / depois": a mesma página, a do PDF,
    diminuída. Falha no código antigo (a tela desenhava outra, a 110 pontos por polegada)."""
    from ui.tela_conferir import ABA_ANGULO, ABA_MOVER, DUAS, UMA

    tela._escolher_filtro(filtro)
    _assentar(tela)
    do_pdf = _do_pdf(tela, tmp_path, monkeypatch)
    tela.escolher_ferramenta("mao")
    _assentar(tela)
    assert _igual_reduzida(tela.editor_selecao._img, do_pdf), "Mão"
    for ferramenta, aba in (("endireitar", ABA_ANGULO), ("mover", ABA_MOVER)):
        tela.escolher_ferramenta(ferramenta)
        _assentar(tela)
        assert _igual_reduzida(_numpy(tela.visualizadores[aba]._pixmap), do_pdf), ferramenta
    tela.escolher_ferramenta("mao")
    tela.botao_antes_depois.click()
    _assentar(tela)
    assert _igual_reduzida(_numpy(tela.vista_antes_depois.depois), do_pdf), "o depois do antes / depois"
    tela.botao_antes_depois.click()
    tela.definir_mostrar(DUAS)
    _assentar(tela)
    img, _chave = tela._previa_do_lado_a_lado(0, 10)
    assert _igual_reduzida(img, do_pdf), "Duas lado a lado"
    tela.definir_mostrar(UMA)


def test_tem_que_barrar_d1046_a_pagina_de_antes_fica_ate_a_nova_chegar(tela, filtradas):
    """Trocar o filtro: a página de antes continua na tela, com a bolinha, e a primeira que entra no lugar já é a do
    PDF. Nenhum desenho pequeno é feito."""
    tela.escolher_ferramenta("mao")
    _assentar(tela)
    de_antes = tela.editor_selecao._img
    filtradas.clear()
    tela._escolher_filtro(MAGICO_PRO)
    assert tela.editor_selecao._img is de_antes, "a página de antes sumiu"
    tela._acertar_as_bolinhas()
    assert tela.bolinha_da_pagina.carregando
    _esperar(lambda: tela.editor_selecao._img is not de_antes, "a página no filtro novo")
    assert tela.editor_selecao._img is tela.previas.ja_pronta(0, tela._dpi_atual)
    _assentar(tela)
    tela._acertar_as_bolinhas()
    assert not tela.bolinha_da_pagina.carregando
    assert filtradas and min(max(f[1], f[2]) for f in filtradas) > 1000, f"desenhou pequeno: {filtradas}"


# --- a regua ------------------------------------------------------------------------------------------

def test_tem_que_barrar_d1052_a_regua_muda_a_pagina_aos_poucos_sem_soltar(tela, tmp_path, monkeypatch, filtradas):
    """A régua arrastada devagar, sem soltar: a página vai mudando, cada imagem a do PDF de uma posição por onde ela
    passou; ao parar, a da posição em que está; ao soltar, uma ação só no Histórico. Falha no código antigo: durante o
    arrasto a imagem era feita a 55 pontos por polegada."""
    tela.escolher_ferramenta("mao")
    tela._escolher_filtro(PRETO_E_BRANCO)
    _assentar(tela)
    pagina = tela.projeto.paginas[0]
    acoes = len(tela.acoes.feitas)
    mostradas = [tela.editor_selecao._img]
    filtradas.clear()

    def ver():
        if tela.editor_selecao._img is not mostradas[-1]:
            mostradas.append(tela.editor_selecao._img)

    tela.medidor.barra.setSliderDown(True)
    tela._medidor_pegou()
    for valor in range(52, 91, 2):
        tela._medidor_arrastando(valor)
        fim = time.monotonic() + 0.12
        while time.monotonic() < fim:
            QCoreApplication.processEvents()
            ver()
            time.sleep(0.005)
    assert len(mostradas) >= 3, "a página não mudou enquanto a régua andava"
    _esperar(lambda: (ver(), tela.editor_selecao._img is tela.previas.ja_pronta(0, tela._dpi_atual))[1],
             "a da posição em que a régua parou")
    assert pagina.forca_preto == 90 and len(tela.acoes.feitas) == acoes, "gravou antes de soltar"
    alturas = {f[1] for f in filtradas if f[0] == 0}
    assert len(alturas) == 1 and alturas.pop() > 1000, f"desenho fora do tamanho do PDF: {filtradas}"
    posicoes = [f[3] for f in filtradas if f[0] == 0]
    assert posicoes == sorted(posicoes) and posicoes[-1] == 90 and len(posicoes) < 20, posicoes

    # cada imagem mostrada é a do PDF numa das posições desenhadas
    candidatas = {}
    for forca in sorted(set(posicoes)):
        copia = copy.deepcopy(tela.projeto)
        copia.paginas[0].forca_preto = forca
        candidatas[forca] = _paginas_do_pdf(copia, tmp_path / f"f{forca}.pdf", monkeypatch)[0]
    for img in mostradas[1:]:
        assert any(_igual_reduzida(img, c) for c in candidatas.values()), "mostrou uma imagem que não é a do PDF"
    assert _igual_reduzida(mostradas[-1], candidatas[90])

    tela.medidor.barra.setSliderDown(False)
    tela._medidor_soltou(90)
    assert len(tela.acoes.feitas) == acoes + 1, "uma ação só, ao soltar"
    _assentar(tela)
    assert _igual_reduzida(tela.editor_selecao._img, candidatas[90])


# --- o girar --------------------------------------------------------------------------------------------

@pytest.mark.parametrize("ferramenta", ["mao", "endireitar", "mover"])
def test_tem_que_barrar_d1050_o_girar_vira_na_hora_e_a_que_fica_e_a_do_pdf(tela, tmp_path, monkeypatch, filtradas, ferramenta):
    """No clique do Girar a imagem que já está na tela vira, sem filtro; a do motor entra depois. Dois cliques
    seguidos: só o último giro é desenhado. Falha no código antigo: a tela ficava na de antes, sem virar."""
    from core import girar
    from ui.tela_conferir import ABA_ANGULO, ABA_MOVER

    tela.escolher_ferramenta(ferramenta)
    _assentar(tela)

    def na_tela():
        if ferramenta == "mao":
            return tela.editor_selecao._img
        return _numpy(tela.visualizadores[{"endireitar": ABA_ANGULO, "mover": ABA_MOVER}[ferramenta]]._pixmap)

    de_antes = na_tela().copy()
    filtradas.clear()
    tela.barra_girar.definir_alcance(girar.ALCANCE_ESTA)
    tela._girar_folhas(girar.GIRO_DIREITA)
    assert np.array_equal(na_tela(), cv2.rotate(de_antes, cv2.ROTATE_90_CLOCKWISE)), "não virou na hora"
    tela._girar_folhas(girar.GIRO_DIREITA)
    assert np.array_equal(na_tela(), cv2.rotate(de_antes, cv2.ROTATE_180)), "o segundo clique não virou"
    assert not filtradas or max(f[1] for f in filtradas) > 1000
    assert tela.projeto.folhas[0].rotacao == 180
    _assentar(tela)
    da_pagina = [f for f in filtradas if f[0] == 0]
    assert len(da_pagina) <= 2, f"desenhou giros do meio: {da_pagina}"
    assert _igual_reduzida(na_tela(), _do_pdf(tela, tmp_path, monkeypatch))


# --- o zoom ---------------------------------------------------------------------------------------------

@pytest.mark.parametrize("ferramenta", ["mao", "endireitar", "mover"])
def test_tem_que_barrar_d1045_o_zoom_mostra_a_pagina_em_tamanho_real_sem_filtro(tela, tmp_path, monkeypatch, filtradas, ferramenta):
    """Com zoom, a peça passa a ter a imagem de tamanho real (a do PDF, ponto por ponto); sem zoom, volta à diminuída.
    O filtro não roda nenhuma vez. Falha no código antigo: a imagem pequena era esticada."""
    from ui.tela_conferir import ABA_ANGULO, ABA_MOVER

    tela.escolher_ferramenta(ferramenta)
    _assentar(tela)
    do_pdf = _do_pdf(tela, tmp_path, monkeypatch)
    vista = (tela.editor_selecao if ferramenta == "mao"
             else tela.visualizadores[{"endireitar": ABA_ANGULO, "mover": ABA_MOVER}[ferramenta]])
    filtradas.clear()
    for _ in range(7):
        tela.mudar_o_zoom(tela.PASSO_DO_ZOOM)
    assert vista.zoom > 4
    assert (vista._pixmap.height(), vista._pixmap.width()) == do_pdf.shape[:2], "a de tamanho real"
    assert np.array_equal(_numpy(vista._pixmap), do_pdf if do_pdf.ndim == 3 else cv2.cvtColor(
        do_pdf, cv2.COLOR_GRAY2BGR))
    tela.mudar_o_zoom(None)
    assert vista._pixmap.height() < do_pdf.shape[0]
    _assentar(tela)
    assert not filtradas, f"o zoom refez o filtro: {filtradas}"


# --- desfazer ---------------------------------------------------------------------------------------------

def test_tem_que_barrar_d1053_desfazer_nao_joga_fora_as_paginas_prontas(tela, filtradas):
    """Desfazer uma mudança numa página: a de antes volta na hora, e nenhuma página é refeita. Idem refazer e voltar
    pelo painel Histórico. Falha no código antigo: cada um jogava fora o livro inteiro."""
    tela.escolher_ferramenta("mao")
    tela.ir_para_pagina(1)
    tela._escolher_filtro(MELHORAR)
    _assentar(tela)
    tela.ir_para_pagina(0)
    _assentar(tela)
    no_melhorar = tela.editor_selecao._img
    tela._escolher_filtro(ORIGINAL)
    _assentar(tela)
    no_original = tela.editor_selecao._img
    filtradas.clear()
    tela.desfazer()
    assert tela.editor_selecao._img is no_melhorar, "a de antes não voltou na hora"
    tela.refazer()
    assert tela.editor_selecao._img is no_original
    tela._voltar_no_historico(len(tela.acoes.feitas) - 1)
    assert tela.editor_selecao._img is no_melhorar
    assert tela.previas.ja_pronta(1, tela._dpi_atual) is not None, "a outra página foi jogada fora"
    _assentar(tela)
    assert not filtradas, f"refez páginas prontas: {filtradas}"


def test_d1053_o_aviso_que_o_desenho_pos_volta_com_o_refazer(tela, monkeypatch):
    """A ação guarda os avisos da hora dela, antes de a página ser desenhada e medida. Refazendo, a página volta
    pronta, sem ser desenhada: o aviso que o desenho tinha posto tem de voltar junto."""
    filtrar = P._filtrar

    def com_aviso(projeto, pagina, img, *a, **k):
        saida = filtrar(projeto, pagina, img, *a, **k)
        P._anotar(pagina, "aviso de prova", pagina.filtro == MAGICO_PRO)
        return saida

    monkeypatch.setattr(P, "_filtrar", com_aviso)
    pagina = tela.projeto.paginas[0]
    tela._escolher_filtro(MAGICO_PRO)
    _assentar(tela)
    assert "aviso de prova" in pagina.alertas
    tela.desfazer()
    _assentar(tela)
    assert "aviso de prova" not in tela.projeto.paginas[0].alertas
    tela.refazer()
    assert "aviso de prova" in tela.projeto.paginas[0].alertas, "o aviso sumiu no refazer"


def test_d1053_a_memoria_tem_limite_em_megabytes(tela, monkeypatch):
    """Acima do limite saem as de tamanho real mais antigas, depois as outras, também as dos estados por onde a página
    da vez passou (a régua deixa uma por posição); a da vez, como está, fica."""
    import ui.tarefas as T

    monkeypatch.setattr(T, "LIMITE_DE_MEMORIA_MB", 6)
    tela.ir_para_pagina(2)
    tela._escolher_filtro(MAGICO_PRO)
    _assentar(tela)
    previas = tela.previas
    total = (sum(g.imagem.nbytes for g in previas._cache.values())
             + sum(i.nbytes for i in previas._em_tamanho_real.values()))
    da_vez = previas.em_tamanho_real(2, pedir=False)
    assert da_vez is not None and previas.ja_pronta(2, tela._dpi_atual) is not None
    assert len(previas._em_tamanho_real) == 1, "sobrou a de tamanho real de outra página"
    diminuida = previas.ja_pronta(2, tela._dpi_atual)
    assert total <= max(6 * 1024 * 1024, da_vez.nbytes + diminuida.nbytes), "passou do limite"


def test_d1053_mover_nao_refaz_a_pagina(tela, filtradas):
    """Mover e redimensionar aproveitam a página com o filtro pronto: nada é desenhado, e a mesma imagem continua
    (a marca "mexida à mão" do Mover também não conta). O lugar novo aparece na miniatura e no "Duas lado a lado"."""
    tela.escolher_ferramenta("mover")
    _assentar(tela)
    de_antes = tela.previas.ja_pronta(0, tela._dpi_atual)
    composta = tela._assinatura_do_como_sai(0)
    filtradas.clear()
    assert tela._gravar_o_conteudo(0.8, (0.1, 0.05), "mover")
    assert tela.previas.ja_pronta(0, tela._dpi_atual) is de_antes
    _assentar(tela)
    assert not filtradas, f"mover refez a página: {filtradas}"
    assert tela._assinatura_do_como_sai(0) != composta


def test_d1053_trocar_ou_fechar_o_livro_solta_as_imagens(tela):
    """Ao parar (livro trocado ou fechado), o gerenciador não fica com nenhuma imagem: ele pode durar até a janela
    fechar, e cada livro aberto deixaria centenas de MB para trás."""
    previas = tela.previas
    assert previas._cache and previas._em_tamanho_real
    previas.parar()
    assert not previas._cache and not previas._em_tamanho_real and previas._guardados is None
    assert previas.ja_pronta(0, tela._dpi_atual) is None


def test_d621_cortar_marcar_e_desfazer_sem_esperar_a_pagina_nova(tela):
    """Como a pessoa faz, com a página à vista e sem esperar nenhum desenho: corta, marca uma gravura à mão por cima da
    página de antes (que continua na tela, D-1046) e já desfaz o corte só nesta página. Nada pede para esperar as
    marcações, e a marca continua lá, sobre a página."""
    from core import etapas
    from core.selecao import GRAVURA, MAO, retangulo
    from core.zonas_na_folha import paginas_por_converter

    tela.escolher_ferramenta("mao")
    _assentar(tela)
    tela._mover_recorte((0.06, 0.05, 0.86, 0.88))
    assert tela.editor_selecao._img is not None, "a página sumiu ao cortar"
    tela.editor_selecao.selecao.acrescentar(retangulo(0.2, 0.2, 0.5, 0.5, tipo=GRAVURA, origem=MAO))
    tela._selecao_mudou()
    assert paginas_por_converter(tela.projeto) == []
    assert tela.desfazer_nesta_pagina(0, [etapas.CORTAR]), "pediu para esperar"
    _assentar(tela)
    pagina = tela.projeto.paginas[0]
    assert pagina.recorte == (0.0, 0.0, 1.0, 1.0) or list(pagina.recorte) == [0.0, 0.0, 1.0, 1.0]
    assert [r for r in pagina.obter_selecao().regioes if r.origem == MAO]

