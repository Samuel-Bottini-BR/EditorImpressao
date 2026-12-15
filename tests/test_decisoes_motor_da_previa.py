"""As decisões do Samuel sobre a página grande da tela (o motor da prévia), uma prova de comportamento para cada.

D-1058 (Samuel, 14/12/2026, à pergunta "Posso incluir na ordem que o agente ligue cada caixinha dos filtros, uma por uma,
e compare a tela com o PDF?": "Sim"): cada caixinha do painel "Filtro da página", em cada filtro onde ela aparece, é
clicada de verdade; a página grande tem de ser a página do PDF, diminuída pela conta do programa
(core/motor_da_pagina.diminuir), ponto por ponto. Clicada de novo, a página volta igual à de antes. Cada prova cobra
também que a caixinha mudou a página do PDF: senão ela não provaria nada.

O livro é pequeno e feito aqui (as páginas de verdade não estão no git; nelas a mesma conferência foi feita em
relatorios/motor-da-previa-2026-12-12/parte1/caixinhas.py). A página tem o que cada caixinha muda: uma iluminura, uma
foto, letra preta e letra vermelha, uma faixa escura com letra clara e a luz desigual. Nada do programa é trocado: a gravura é achada
pelo detector de verdade, e o texto, pelo leitor de verdade.

As outras decisões do motor (12/12/2026; a D-649 é de 07/11), com o livro de tests/test_motor_da_previa.py e a janela de
tests/test_motor_da_previa_na_tela.py:
  D-649: "o resultado final tem que sair como a edição foi mostrada no preview" - a página movida sai no PDF como a página
         grande a mostra (as miniaturas são de outra parte do trabalho);
  D-1048: "o que não pode acontecer é transformar a previa em resultado final [...] de pdf***" - o PDF é feito do começo ao
          fim, e o que a tela desenhou não o muda;
  D-1050: "Fazemos o Girar como o ScanTailor: vira na hora, e o motor refaz a página por trás?" "ok";
  D-1052: "a cada parada do dedo, se eu mover tem que mudar gradualmente" - a régua;
  D-1053: guardar a folha aberta e a página com o filtro pronto; desfazer, refazer e o Histórico sem jogar fora as páginas
          prontas: "ok".
Os `test_tem_que_barrar_*` falham no código de antes do motor (`e46be347`), pela conferência.
"""

from __future__ import annotations

import copy
import shutil
import threading
import time

import cv2
import numpy as np
import pytest

pytest.importorskip("PySide6")

from PySide6.QtCore import QCoreApplication  # noqa: E402

from core import pipeline as P  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, ORIGINAL, PRETO_E_BRANCO  # noqa: E402
from core.selecao import GRAVURA, MAO, retangulo  # noqa: E402
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401, E402 - fixtures
from tests.test_motor_da_previa import FOLHAS, _paginas_do_pdf, _projeto, pdf  # noqa: F401, E402 - fixture e ajudas
from tests.test_motor_da_previa_na_tela import (  # noqa: F401, E402 - fixtures e ajudas
    _assentar, _do_pdf, _esperar, _igual_reduzida, _numpy, filtradas)
from tests.test_motor_da_previa_na_tela import tela as tela_do_motor  # noqa: F401, E402 - fixture (aqui, `tela` é outra)

RESPEITAR = "Respeitar as gravuras achadas"
CINZA = "Gravuras em tons de cinza"
SO_AS_LETRAS = "Só as letras"
CLARO_NO_ESCURO = "Letra clara em fundo escuro"
COR_DAS_LETRAS = "Letras com a cor delas"
REDUZIR = "Reduzir cores"
IGUALAR = "Igualar a luz da página"
SUAVIZAR = "Suavizar as letras"

# As caixinhas que o painel mostra em cada filtro, de cima para baixo. Caixinha nova no painel: a prova da lista falha, e
# ela entra aqui (e ganha a prova dela sozinha).
CAIXINHAS = {
    PRETO_E_BRANCO: [RESPEITAR, CINZA, SO_AS_LETRAS, CLARO_NO_ESCURO, COR_DAS_LETRAS, REDUZIR, IGUALAR, SUAVIZAR],
    MELHORAR: [RESPEITAR, CLARO_NO_ESCURO, REDUZIR, IGUALAR],
    MAGICO_PRO: [RESPEITAR, CLARO_NO_ESCURO, REDUZIR, IGUALAR],
    ORIGINAL: [RESPEITAR],
}
# No Preto e branco a "Reduzir cores" só vale com a "Letras com a cor delas" marcada (é o que o balão dela diz): a prova
# marca as duas.
PRECISA_DE = {(PRETO_E_BRANCO, REDUZIR): COR_DAS_LETRAS}


# --- o livro -------------------------------------------------------------------------------------------

def _pagina() -> np.ndarray:
    """Uma página de 1200 x 1680 pontos, a 300 por polegada (10 x 14 cm)."""
    img = np.full((1680, 1200, 3), (176, 214, 232), np.uint8)
    sorte = np.random.default_rng(11)

    def pintura(largura, altura):
        """Manchas de cor que passam de uma para a outra, com o grão de uma foto."""
        manchas = sorte.uniform(30, 235, (altura // 98, largura // 106, 3)).astype(np.float32)
        manchas = cv2.resize(manchas, (largura, altura), interpolation=cv2.INTER_CUBIC)
        return np.clip(manchas + sorte.normal(0, 9, manchas.shape), 0, 255).astype(np.uint8)

    # a iluminura: um desenho a pena por cima da pintura (o Preto e branco a guarda com a cor). Ao lado das letras, uma
    # foto, sem o desenho (o Preto e branco a deixa cinza; o "Só as letras", com a cor)
    iluminura = pintura(960, 690)
    for _ in range(150):
        centro = (int(sorte.integers(0, 960)), int(sorte.integers(0, 690)))
        eixos = (int(sorte.integers(20, 110)), int(sorte.integers(12, 70)))
        cv2.ellipse(iluminura, centro, eixos, float(sorte.integers(0, 180)), 0, 300, (20, 30, 60), 4, cv2.LINE_AA)
    img[110:800, 120:1080] = iluminura
    img[870:1270, 760:1080] = pintura(320, 400)
    # letra preta, letra vermelha, e letra clara numa faixa escura
    for n, (cor, texto) in enumerate((((40, 46, 60), "Nihil obstat quominus"), ((38, 34, 190), "Incipit liber primus"),
                                      ((40, 46, 60), "imprimatur, i. e. tu: a-b"),
                                      ((40, 46, 60), "in principio erat verbum"))):
        cv2.putText(img, texto, (130, 930 + 100 * n), cv2.FONT_HERSHEY_COMPLEX, 1.7, cor, 3, cv2.LINE_AA)
    cv2.rectangle(img, (120, 1330), (1080, 1500), (52, 44, 38), -1)
    cv2.putText(img, "et verbum erat apud", (150, 1440), cv2.FONT_HERSHEY_COMPLEX, 1.7, (214, 226, 232), 3, cv2.LINE_AA)
    # a luz desigual (mais escuro à esquerda) e o grão do scanner
    luz = np.linspace(0.72, 1.0, img.shape[1], dtype=np.float32)[None, :, None]
    grao = np.random.default_rng(7).normal(0, 3, img.shape)
    return np.clip(img * luz + grao, 0, 255).astype(np.uint8)


@pytest.fixture(scope="module")
def livro_das_caixinhas(tmp_path_factory) -> bytes:
    import fitz

    img = _pagina()
    ok, png = cv2.imencode(".png", img)
    assert ok
    doc = fitz.open()
    folha = doc.new_page(width=img.shape[1] * 72 / 300, height=img.shape[0] * 72 / 300)
    folha.insert_image(folha.rect, stream=png.tobytes())
    dados = doc.tobytes()
    doc.close()
    return dados


# --- a tela --------------------------------------------------------------------------------------------

@pytest.fixture
def tela(janela, livro_das_caixinhas, tmp_path):  # noqa: F811
    """O livro aberto do zero, sem o Automático, no Zoom (a página limpa), com o painel "Filtro da página" aberto."""
    from ui.tela_conferir import PAINEL_FILTRO

    livro = tmp_path / "livro.pdf"
    livro.write_bytes(livro_das_caixinhas)
    janela.abrir_livro(str(livro))
    janela.show()
    janela.move(-3000, -3000)
    t = janela.tela_conferir
    t.escolher_ferramenta("zoom")
    t.paineis.abrir(PAINEL_FILTRO)
    for parte in t.paineis.filtro_da_pagina.partes.values():
        parte.abrir()
    _na_tela(t)
    return t


def _escolher_o_filtro(tela, filtro: str) -> None:
    """O clique na figurinha do filtro, no painel."""
    if tela.projeto.paginas[0].filtro != filtro:
        tela.paineis.filtro_da_pagina.filtro_escolhido.emit(filtro)


def _na_tela(tela) -> np.ndarray:
    """A página grande, depois de nada mais estar sendo desenhado."""
    _assentar(tela)
    _esperar(lambda: tela.editor_selecao._img is not None
             and tela.editor_selecao._img is tela.previas.ja_pronta(0, tela._dpi_atual), "a página na tela")
    return tela.editor_selecao._img.copy()


def _caixinhas_a_vista(tela) -> dict:
    """As caixinhas do painel à vista agora, pelo nome, na ordem de cima para baixo."""
    from PySide6.QtCore import QPoint
    from PySide6.QtWidgets import QCheckBox

    painel = tela.paineis.filtro_da_pagina
    achadas = [c for c in painel.findChildren(QCheckBox) if c.isVisibleTo(painel)]
    return {c.text(): c for c in sorted(achadas, key=lambda c: c.mapTo(painel, QPoint(0, 0)).y())}


def _diminuida(tela, do_pdf: np.ndarray) -> np.ndarray:
    from core.motor_da_pagina import diminuir

    return diminuir(do_pdf, tela.projeto.qualidade_dpi, tela._dpi_atual)


def _cor(img: np.ndarray) -> np.ndarray:
    return img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


def _igual(a: np.ndarray, b: np.ndarray) -> bool:
    return a.shape[:2] == b.shape[:2] and np.array_equal(_cor(a), _cor(b))


# --- D-1058: cada caixinha ----------------------------------------------------------------------------------

@pytest.mark.parametrize("filtro", list(CAIXINHAS))
def test_d1058_as_caixinhas_que_o_painel_mostra(tela, filtro):
    """As caixinhas à vista em cada filtro são as da lista CAIXINHAS, e nenhuma ficou sem a prova dela."""
    _escolher_o_filtro(tela, filtro)
    _na_tela(tela)
    assert list(_caixinhas_a_vista(tela)) == CAIXINHAS[filtro]


@pytest.mark.parametrize("filtro, nome", [(f, n) for f, nomes in CAIXINHAS.items() if f != ORIGINAL for n in nomes])
def test_d1058_com_a_caixinha_trocada_a_tela_e_a_pagina_do_pdf(tela, tmp_path, monkeypatch, filtro, nome):
    """Clicar na caixinha muda a página do PDF, e a página grande da tela é essa mesma página, diminuída. Clicar de
    novo devolve a de antes, ponto por ponto."""
    _escolher_o_filtro(tela, filtro)
    if (filtro, nome) in PRECISA_DE:
        _na_tela(tela)
        _caixinhas_a_vista(tela)[PRECISA_DE[filtro, nome]].click()
    antes = _na_tela(tela)
    pdf_antes = _paginas_do_pdf(tela.projeto, tmp_path / "antes.pdf", monkeypatch)[0]
    assert _igual(antes, _diminuida(tela, pdf_antes)), f"{filtro}, antes do clique: a tela não é a página do PDF"

    caixa = _caixinhas_a_vista(tela)[nome]
    de_fabrica = caixa.isChecked()
    caixa.click()
    trocada = _na_tela(tela)
    assert _caixinhas_a_vista(tela)[nome].isChecked() != de_fabrica, "o clique não trocou a caixinha"
    pdf_trocada = _paginas_do_pdf(tela.projeto, tmp_path / "trocada.pdf", monkeypatch)[0]
    assert not _igual(pdf_antes, pdf_trocada), f"{nome}, {filtro}: a caixinha não mudou o PDF (a prova não vale)"
    assert _igual(trocada, _diminuida(tela, pdf_trocada)), f"{nome}, {filtro}: a tela não é a página do PDF"

    _caixinhas_a_vista(tela)[nome].click()
    assert _igual(_na_tela(tela), antes), f"{nome}, {filtro}: clicada de novo, a página não voltou igual"


@pytest.mark.parametrize("filtro, nome", [(ORIGINAL, RESPEITAR), (PRETO_E_BRANCO, REDUZIR)])
def test_d1058_a_caixinha_que_nao_muda_nada_nao_muda_nem_a_tela_nem_o_pdf(tela, tmp_path, monkeypatch, filtro, nome):
    """Duas caixinhas aparecem e, sozinhas, não mudam a página: a "Respeitar as gravuras achadas" no Original (não há
    filtro que respeite nada, D-586) e a "Reduzir cores" no Preto e branco (ver PRECISA_DE). A tela e o PDF concordam
    nisso."""
    _escolher_o_filtro(tela, filtro)
    antes = _na_tela(tela)
    pdf_antes = _paginas_do_pdf(tela.projeto, tmp_path / "antes.pdf", monkeypatch)[0]
    assert _igual(antes, _diminuida(tela, pdf_antes))
    caixa = _caixinhas_a_vista(tela)[nome]
    de_fabrica = caixa.isChecked()
    caixa.click()
    assert _igual(_na_tela(tela), antes) and _caixinhas_a_vista(tela)[nome].isChecked() != de_fabrica
    assert _igual(_paginas_do_pdf(tela.projeto, tmp_path / "trocada.pdf", monkeypatch)[0], pdf_antes)


# --- D-649: o PDF sai como a edicao foi mostrada ----------------------------------------------------------------

def _pintada_no_mover(vista) -> np.ndarray:
    """A área branca com a página no lugar em que a ferramenta Mover a pinta."""
    (largura, altura), (x, y, w, h) = vista._folha_do_mover, vista._retangulo_conteudo
    folha = np.full((altura, largura, 3), 255, np.uint8)
    pagina = cv2.resize(_numpy(vista._pixmap), (round(w * largura), round(h * altura)), interpolation=cv2.INTER_AREA)
    x, y = round(x * largura), round(y * altura)
    dentro = pagina[max(0, -y):altura - y, max(0, -x):largura - x]
    folha[max(0, y):max(0, y) + dentro.shape[0], max(0, x):max(0, x) + dentro.shape[1]] = dentro
    return folha


def _pontos_diferentes(da_tela: np.ndarray, do_pdf: np.ndarray) -> float:
    """Quantos por cento dos pontos da tela não têm igual no PDF a até um ponto dali, nem os do PDF na tela (a página
    movida é posta no lugar já diminuída: a beirada de uma letra pode cair no ponto vizinho; a letra que falta, não)."""
    a, vizinhos = _cor(da_tela), np.ones((3, 3), np.uint8)
    b = _cor(cv2.resize(do_pdf, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_AREA))

    def sem_igual(de, em):
        acima = de.astype(int) - cv2.dilate(em, vizinhos)
        abaixo = cv2.erode(em, vizinhos).astype(int) - de
        return 100 * float((np.maximum(acima, abaixo).max(axis=2) > 64).mean())
    return max(sem_igual(a, b), sem_igual(b, a))


@pytest.mark.parametrize("filtro", [PRETO_E_BRANCO, MELHORAR, MAGICO_PRO])
def test_tem_que_barrar_d649_a_pagina_movida_sai_no_pdf_como_a_pagina_grande_a_mostra(
        tela_do_motor, tmp_path, monkeypatch, filtro):
    """O caso dele: a página subida 17% na ferramenta Mover (o que passa da beirada de cima não sai). A ferramenta Mover, o
    "Duas lado a lado" e o depois do "antes / depois" mostram a página do PDF: as mesmas letras, no mesmo lugar. Falha no
    código antigo (a página da tela era outro desenho, com letras a menos)."""
    from ui.tela_conferir import ABA_MOVER, DUAS, UMA

    tela = tela_do_motor
    tela._escolher_filtro(filtro)
    tela.escolher_ferramenta("mover")
    _assentar(tela)
    sem_mover = _do_pdf(tela, tmp_path, monkeypatch)
    assert tela._gravar_o_conteudo(1.0, (0.0, -0.17), "mover")
    _assentar(tela)
    do_pdf = _do_pdf(tela, tmp_path, monkeypatch)
    subiu = round(0.17 * do_pdf.shape[0])
    assert _pontos_diferentes(sem_mover[subiu:], do_pdf[:-subiu]) < 0.1, "o PDF não saiu com a página subida"

    vistas = {"Mover": _pintada_no_mover(tela.visualizadores[ABA_MOVER])}
    tela.botao_antes_depois.click()
    _assentar(tela)
    vistas["o depois do antes / depois"] = _numpy(tela.vista_antes_depois.depois)
    tela.botao_antes_depois.click()
    tela.definir_mostrar(DUAS)
    _assentar(tela)
    vistas["Duas lado a lado"] = tela._previa_do_lado_a_lado(0, 10)[0]
    tela.definir_mostrar(UMA)
    for onde, img in vistas.items():
        diferentes = _pontos_diferentes(img, do_pdf)
        assert diferentes < 0.1, f"{onde}, {filtro}: o PDF não saiu como a tela mostrava ({diferentes:.2f}% dos pontos)"


# --- D-1048: o PDF nao muda por causa da tela ------------------------------------------------------------------

def test_d1048_o_que_a_tela_desenhou_nao_muda_o_pdf(janela, pdf, tmp_path, monkeypatch):  # noqa: F811
    """O mesmo livro, com as mesmas escolhas: gerado sem a tela ter desenhado nada e gerado depois de a pessoa olhar as
    páginas, dar zoom, girar e desfazer, o PDF é o mesmo, ponto por ponto."""
    from core import girar

    livros = [tmp_path / nome for nome in ("olhado.pdf", "nunca_olhado.pdf")]     # dois arquivos: nada guardado de um serve ao outro
    for livro in livros:
        shutil.copyfile(pdf, livro)
    janela.abrir_livro(str(livros[0]))
    tela = janela.tela_conferir
    for i in range(FOLHAS):
        tela.ir_para_pagina(i)
        tela._escolher_filtro([PRETO_E_BRANCO, MELHORAR, MAGICO_PRO][i])
    nunca_olhado = copy.deepcopy(tela.projeto)
    nunca_olhado.caminho_entrada = str(livros[1])
    assert not any(p.selecao for p in nunca_olhado.paginas), "a tela já tinha desenhado"
    for i in range(FOLHAS):
        tela.ir_para_pagina(i)
        _assentar(tela)
    tela.mudar_o_zoom(tela.PASSO_DO_ZOOM)
    tela.mudar_o_zoom(None)
    tela._girar_folhas(girar.GIRO_DIREITA)
    _assentar(tela)
    tela.desfazer()
    _assentar(tela)
    olhado = _paginas_do_pdf(tela.projeto, tmp_path / "a.pdf", monkeypatch)
    do_comeco = _paginas_do_pdf(nunca_olhado, tmp_path / "b.pdf", monkeypatch)
    assert len(olhado) == len(do_comeco) == FOLHAS
    for n, (a, b) in enumerate(zip(olhado, do_comeco), 1):
        assert np.array_equal(a, b), f"página {n}: o que a tela desenhou mudou o PDF"


def test_d1048_o_pdf_nunca_usa_os_guardados_da_tela(pdf, tmp_path, monkeypatch):
    """O PDF é feito do começo ao fim, mesmo num fio em que a tela deixou os guardados dela."""
    from core import motor_da_pagina as M

    class Proibido:
        def __getattr__(self, nome):
            raise AssertionError(f"o PDF usou o guardado da tela ({nome})")

    with M.usando(Proibido()):
        assert len(_paginas_do_pdf(_projeto(pdf), tmp_path / "saida.pdf", monkeypatch)) == FOLHAS


# --- D-1050: o Girar -------------------------------------------------------------------------------------------

@pytest.mark.parametrize("ferramenta", ["mao", "endireitar", "mover"])
def test_tem_que_barrar_d1050_o_girar_vira_na_hora_e_a_que_fica_e_a_do_pdf(tela_do_motor, tmp_path, monkeypatch, filtradas, ferramenta):
    """No clique do Girar a imagem que já está na tela vira, sem filtro; a do motor entra depois. Dois cliques
    seguidos: só o último giro é desenhado. Falha no código antigo: a tela ficava na de antes, sem virar."""
    tela = tela_do_motor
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


# --- D-1052: a regua -------------------------------------------------------------------------------------------

def test_tem_que_barrar_d1052_a_regua_muda_a_pagina_aos_poucos_sem_soltar(tela_do_motor, tmp_path, monkeypatch, filtradas):
    """A régua arrastada devagar, sem soltar: a página vai mudando, cada imagem a do PDF de uma posição por onde ela
    passou; ao parar, a da posição em que está; ao soltar, uma ação só no Histórico. Falha no código antigo: durante o
    arrasto a imagem era feita a 55 pontos por polegada."""
    tela = tela_do_motor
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
    # (quantas sao puladas depende da maquina; que sao puladas, o teste de baixo cobra)
    assert posicoes == sorted(set(posicoes)) and posicoes[-1] == 90, posicoes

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


def test_d1052_com_um_desenho_andando_so_a_ultima_posicao_da_regua_e_desenhada(tela_do_motor, monkeypatch, filtradas):
    """Um desenho por vez: enquanto o primeiro não acaba, a régua passa por dez posições; o seguinte já é o da última.
    (O desenho é segurado de propósito, depois de feito, para não depender da velocidade da máquina.)"""
    tela = tela_do_motor
    tela.escolher_ferramenta("mao")
    tela._escolher_filtro(PRETO_E_BRANCO)
    _assentar(tela)
    solta, filtrar = threading.Event(), P._filtrar

    def segurar(*a, **k):
        saida = filtrar(*a, **k)
        solta.wait(60)
        return saida

    monkeypatch.setattr(P, "_filtrar", segurar)
    filtradas.clear()
    tela.medidor.barra.setSliderDown(True)
    tela._medidor_pegou()
    tela._medidor_arrastando(52)
    _esperar(lambda: filtradas, "o primeiro desenho começar")
    for valor in range(54, 74, 2):
        tela._medidor_arrastando(valor)
        fim = time.monotonic() + 0.05
        while time.monotonic() < fim:
            QCoreApplication.processEvents()
            time.sleep(0.005)
    solta.set()
    _assentar(tela)
    assert [f[3] for f in filtradas if f[0] == 0] == [52, 72], filtradas
    tela.medidor.barra.setSliderDown(False)
    tela._medidor_soltou(72)


# --- D-1053: os guardados e o desfazer -------------------------------------------------------------------------

def _marcar_a_mao(pagina) -> None:
    selecao = pagina.obter_selecao()
    selecao.acrescentar(retangulo(0.2, 0.1, 0.6, 0.3, tipo=GRAVURA, origem=MAO))
    pagina.guardar_selecao(selecao)


MUDANCAS = [
    ("nada", lambda pr, f, p: None),
    ("trocar o filtro", lambda pr, f, p: setattr(p, "filtro", MAGICO_PRO)),
    ("a régua", lambda pr, f, p: setattr(p, "intensidade_magico", 80)),
    ("o corte à mão", lambda pr, f, p: setattr(p, "recorte", (0.08, 0.06, 0.8, 0.85))),
    ("a régua de novo", lambda pr, f, p: setattr(p, "intensidade_magico", 30)),
    ("endireitar à mão", lambda pr, f, p: setattr(p, "angulo_manual", 1.3)),
    ("girar", lambda pr, f, p: setattr(f, "rotacao", 90)),
    ("marcar à mão", lambda pr, f, p: _marcar_a_mao(p)),
    ("mover", lambda pr, f, p: setattr(p, "conteudo_deslocamento", (0.1, 0.0))),
    ("margens", lambda pr, f, p: setattr(pr, "margens_iguais", True)),
    ("preto e branco", lambda pr, f, p: setattr(p, "filtro", PRETO_E_BRANCO)),
    ("força do preto", lambda pr, f, p: setattr(p, "forca_preto", 75)),
    ("dividir", lambda pr, f, p: (setattr(f, "dividir", True), setattr(p, "metade", "direita"),
                                  setattr(f, "rotacao", 0))),
    ("girar só a metade", lambda pr, f, p: setattr(p, "giro_da_pagina", 180)),
    ("a linha de dividir", lambda pr, f, p: setattr(f, "posicao_corte", 0.45)),
    ("juntar", lambda pr, f, p: (setattr(f, "dividir", False), setattr(p, "metade", "inteira"))),
    ("original", lambda pr, f, p: setattr(p, "filtro", ORIGINAL)),
    ("deixar em branco", lambda pr, f, p: setattr(p, "em_branco", True)),
    ("trazer de volta", lambda pr, f, p: (setattr(p, "em_branco", False), setattr(p, "filtro", MELHORAR))),
    ("cortar seguindo o conteúdo", lambda pr, f, p: (setattr(pr, "cortar_pelo_conteudo", True),
                                                      setattr(p, "recorte", None))),
]


def test_d1053_com_os_guardados_a_pagina_e_identica_a_feita_do_comeco(pdf, monkeypatch):
    """Depois de cada mudança, a página feita aproveitando a folha aberta e a página preparada é a mesma, ponto por
    ponto, da feita do começo ao fim. E desfazer uma por uma, de trás para a frente, idem."""
    from core import motor_da_pagina as M
    from core.pdf_io import abrir_pdf

    projeto = _projeto(pdf)
    folha, pagina = projeto.folhas[0], projeto.paginas[0]
    guardados = M.Guardados(0)
    doc = abrir_pdf(pdf)
    voltas = []
    abertas = []
    abrir = P.pagina_para_array
    monkeypatch.setattr(P, "pagina_para_array", lambda *a, **k: (abertas.append(1), abrir(*a, **k))[1])

    def conferir(nome):
        do_comeco, _ = P.renderizar_pagina(doc, copy.deepcopy(projeto), copy.deepcopy(pagina), dpi=300)
        antes = len(abertas)
        with M.usando(guardados):
            com_guardados, _ = P.renderizar_pagina(doc, projeto, pagina, dpi=300)
        assert np.array_equal(com_guardados, do_comeco), f"depois de {nome}: saiu outra página"
        return len(abertas) - antes

    try:
        for nome, mudar in MUDANCAS:
            voltas.append((nome, copy.deepcopy((vars(projeto), vars(folha), vars(pagina)))))
            mudar(projeto, folha, pagina)
            reaberta = conferir(nome)
            if nome in ("trocar o filtro", "a régua", "o corte à mão", "girar", "força do preto"):
                assert reaberta == 0, f"{nome}: a folha foi aberta de novo à toa"
        for nome, (livro, da_folha, da_pagina) in reversed(voltas):
            projeto.margens_iguais = livro["margens_iguais"]
            projeto.cortar_pelo_conteudo = livro["cortar_pelo_conteudo"]
            vars(folha).update(da_folha)
            vars(pagina).update(da_pagina)
            conferir(f"desfazer: {nome}")
    finally:
        doc.close()


def test_d1053_mover_nao_refaz_a_pagina(tela_do_motor, filtradas):
    """Mover e redimensionar aproveitam a página com o filtro pronto: nada é desenhado, e a mesma imagem continua
    (a marca "mexida à mão" do Mover também não conta). O lugar novo aparece na miniatura e no "Duas lado a lado"."""
    tela = tela_do_motor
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


def test_tem_que_barrar_d1053_desfazer_nao_joga_fora_as_paginas_prontas(tela_do_motor, filtradas):
    """Desfazer uma mudança numa página: a de antes volta na hora, e nenhuma página é refeita. Idem refazer e voltar
    pelo painel Histórico. Falha no código antigo: cada um jogava fora o livro inteiro."""
    tela = tela_do_motor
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
