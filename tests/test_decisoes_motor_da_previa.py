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
"""

from __future__ import annotations

import cv2
import numpy as np
import pytest

pytest.importorskip("PySide6")

from core.filtros import MAGICO_PRO, MELHORAR, ORIGINAL, PRETO_E_BRANCO  # noqa: E402
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401, E402 - fixtures
from tests.test_motor_da_previa import _paginas_do_pdf  # noqa: E402
from tests.test_motor_da_previa_na_tela import _assentar, _esperar  # noqa: E402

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
