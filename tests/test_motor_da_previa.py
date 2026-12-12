"""A página grande da tela é a página do PDF, diminuída (D-1041, D-1043, D-1045, D-1046, D-1048, D-1053).

O bug (Samuel, 11/12/2026): "o preview não respeita nem as mudanças quando estamos lá no automatico e nem quando
aplicamos as mudanças nas pagina". A tela desenhava a página a 110 pontos por polegada, por uma função escrita em
paralelo à do PDF, que a desenha a 300; os filtros decidem diferente conforme o tamanho, e na tela faltavam letras.

O que se cobra aqui, sem janela (a tela está em tests/test_motor_da_previa_na_tela.py):
  1. a página que o gerenciador entrega para a tela é a do PDF reduzida, ponto por ponto, nos três filtros (falha na
     partida `e46be347`, dizendo a diferença);
  2. feita com o que estava guardado (a folha aberta, a página preparada), a página é idêntica à feita do começo ao fim,
     depois de cada tipo de mudança;
  3. a impressão digital muda quando muda qualquer campo, menos os das listas curtas - e mudar um destes não muda a
     imagem;
  4. o PDF nunca usa os guardados da tela.

O livro é feito na hora (as páginas de verdade não estão no git): papel amarelado, letra miúda, um desenho em meio-tom
e a borda escura do scanner. As páginas de verdade foram conferidas em relatorios/motor-da-previa-2026-12-12/parte1/.
"""

from __future__ import annotations

import copy
import dataclasses
import time

import cv2
import numpy as np
import pytest

pytest.importorskip("PySide6")

from PySide6.QtCore import QCoreApplication  # noqa: E402

from core import etapas  # noqa: E402
from core import pipeline as P  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, ORIGINAL, PRETO_E_BRANCO  # noqa: E402
from core.selecao import GRAVURA, MAO, Selecao, retangulo  # noqa: E402
from modelos import ConfigFolha, ConfigPagina, Projeto  # noqa: E402
from tests.test_mesmo_livro_outro_caminho import app, pasta  # noqa: F401, E402 - fixtures

FOLHAS = 3


def _folha(numero: int) -> np.ndarray:
    """Uma folha como sai do scanner, a 300 DPI: 1050 x 1450 pontos."""
    sorte = np.random.default_rng(100 + numero)
    img = np.full((1450, 1050, 3), (196, 218, 228), np.uint8)
    for linha in range(26):
        texto = f"{numero}{linha} Nihil obstat, vencera's: i. e. tu.; a-b, o' ll ij"
        cv2.putText(img, texto, (120, 130 + 34 * linha), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (58, 66, 84), 1, cv2.LINE_AA)
    rampa = np.linspace(70, 200, 420, dtype=np.uint8)
    img[1050:1300, 320:740] = np.dstack([np.tile(rampa, (250, 1))] * 3)
    img[:, :26] = 30                                                     # a borda do scanner
    ruido = sorte.normal(0, 4, img.shape)
    return np.clip(img.astype(np.float32) + ruido, 0, 255).astype(np.uint8)


@pytest.fixture(scope="module")
def pdf(tmp_path_factory) -> str:
    import fitz

    caminho = tmp_path_factory.mktemp("motor") / "livro.pdf"
    doc = fitz.open()
    for n in range(FOLHAS):
        img = _folha(n)
        ok, png = cv2.imencode(".png", img)
        assert ok
        folha = doc.new_page(width=img.shape[1] * 72 / 300, height=img.shape[0] * 72 / 300)
        folha.insert_image(folha.rect, stream=png.tobytes())
    doc.save(str(caminho))
    doc.close()
    return str(caminho)


def _projeto(pdf: str, filtro: str = MELHORAR) -> Projeto:
    """O livro com o cortar, o endireitar e o limpar do Automático ligados."""
    projeto = Projeto(caminho_entrada=pdf, nome="motor")
    projeto.folhas = [ConfigFolha(indice=i, dividir=False) for i in range(FOLHAS)]
    projeto.paginas = [ConfigPagina(indice=i, folha=i, filtro=filtro) for i in range(FOLHAS)]
    for pagina in projeto.paginas:
        etapas.marcar_mexida_a_mao(pagina, etapas.FILTRO)
    return projeto


def _esperar(condicao, segundos: float = 90.0) -> bool:
    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        if condicao():
            return True
        time.sleep(0.01)
    return condicao()


def _paginas_do_pdf(projeto: Projeto, destino, monkeypatch) -> list[np.ndarray]:
    """As imagens que o processar entrega ao escritor do PDF, ponto por ponto."""
    entregues = []
    escrever = P._escrever
    monkeypatch.setattr(P, "_escrever", lambda e, img, mono, p: (entregues.append(img.copy()),
                                                                 escrever(e, img, mono, p))[1])
    copia = copy.deepcopy(projeto)
    copia.caminho_saida = str(destino)
    P.processar(copia)
    monkeypatch.setattr(P, "_escrever", escrever)
    return entregues


# --- 1. a tela e a do PDF ----------------------------------------------------------------------------

@pytest.mark.parametrize("filtro", [PRETO_E_BRANCO, MELHORAR, MAGICO_PRO])
def test_tem_que_barrar_d1041_a_pagina_grande_e_a_do_pdf_diminuida(app, pdf, tmp_path, monkeypatch, filtro):  # noqa: F811
    """A página grande, como o gerenciador a entrega para a tela, é a imagem que vai para o PDF, só reduzida.
    Falha no código antigo: a tela era outro desenho, a 110 pontos por polegada."""
    from ui.tarefas import GerenciadorPrevias
    from ui.tela_conferir import DPI_PREVIA

    projeto = _projeto(pdf, filtro)
    do_pdf = _paginas_do_pdf(projeto, tmp_path / "saida.pdf", monkeypatch)[0]
    previas = GerenciadorPrevias(pdf, projeto)
    try:
        previas.pegar(0, DPI_PREVIA)
        assert _esperar(lambda: previas.ja_pronta(0, DPI_PREVIA) is not None), "a página não chegou"
        da_tela = previas.ja_pronta(0, DPI_PREVIA)
    finally:
        previas.parar()
    reduzida = cv2.resize(do_pdf, (da_tela.shape[1], da_tela.shape[0]), interpolation=cv2.INTER_AREA)
    assert da_tela.ndim == reduzida.ndim, "uma em cor, a outra não"
    diferentes = np.abs(da_tela.astype(int) - reduzida.astype(int)) > 48
    assert np.array_equal(da_tela, reduzida), (
        f"página 1, {filtro}: a tela não é a do PDF ({100 * diferentes.mean():.2f}% dos pontos bem diferentes)")


# --- 2. com os guardados, a mesma pagina -----------------------------------------------------------------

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


def test_d1048_o_pdf_nunca_usa_os_guardados_da_tela(pdf, tmp_path, monkeypatch):
    """O PDF é feito do começo ao fim, mesmo num fio em que a tela deixou os guardados dela."""
    from core import motor_da_pagina as M

    class Proibido:
        def __getattr__(self, nome):
            raise AssertionError(f"o PDF usou o guardado da tela ({nome})")

    with M.usando(Proibido()):
        assert len(_paginas_do_pdf(_projeto(pdf), tmp_path / "saida.pdf", monkeypatch)) == FOLHAS


# --- 3. a impressao digital ----------------------------------------------------------------------------

def _outro_valor(valor):
    """Um valor diferente, do mesmo jeito."""
    if isinstance(valor, bool):
        return not valor
    if valor is None:
        return 7
    if isinstance(valor, (int, float)):
        return valor + 3
    if isinstance(valor, str):
        return valor + "x"
    if isinstance(valor, dict):
        return {**valor, "outro": 1}
    return [*valor, 9]


def _campos(classe):
    return [c.name for c in dataclasses.fields(classe)]


def test_d1053_mudar_qualquer_campo_muda_a_impressao_digital(pdf):
    """Campo por campo, da página, da folha e do livro: a impressão digital muda, menos nos das listas curtas
    (core/motor_da_pagina), cada um com o motivo escrito. Um campo novo entra sozinho."""
    from core import motor_da_pagina as M

    projeto = _projeto(pdf)
    fora = {
        "pagina": {*M.NAO_MUDA_NA_PAGINA, *M.SO_DA_COMPOSICAO_NA_PAGINA},
        "folha": set(M.NAO_MUDA_NA_FOLHA),
        "livro": {*M.NAO_MUDA_NO_LIVRO, *M.SO_DA_COMPOSICAO_NO_LIVRO},
    }
    for motivos in (M.NAO_MUDA_NA_PAGINA, M.NAO_MUDA_NA_FOLHA, M.NAO_MUDA_NO_LIVRO):
        assert all(len(motivo) > 8 for motivo in motivos.values()), "campo de fora sem o motivo"
    quem = {"pagina": (projeto.paginas[0], ConfigPagina), "folha": (projeto.folhas[0], ConfigFolha),
            "livro": (projeto, Projeto)}
    de_antes = P.impressao_da_pagina(projeto, projeto.paginas[0])
    for nome, (coisa, classe) in quem.items():
        campos = _campos(classe)
        assert fora[nome] <= set(campos), f"a lista curta cita campo que não existe: {fora[nome] - set(campos)}"
        for campo in campos:
            if (nome, campo) in (("pagina", "folha"), ("livro", "folhas"), ("livro", "paginas")):
                continue                 # o número da folha (coberto abaixo) e as listas do livro
            valor = getattr(coisa, campo)
            setattr(coisa, campo, _outro_valor(valor))
            mudou = P.impressao_da_pagina(projeto, projeto.paginas[0]) != de_antes
            setattr(coisa, campo, valor)
            assert mudou == (campo not in fora[nome]), f"{nome}.{campo}: mudou={mudou}"
    projeto.paginas[0].folha = 1
    assert P.impressao_da_pagina(projeto, projeto.paginas[0]) != de_antes
    projeto.paginas[0].folha = 0
    projeto.paginas[0].campo_do_futuro = 1
    assert P.impressao_da_pagina(projeto, projeto.paginas[0]) != de_antes, "um campo novo tem de entrar sozinho"


def test_d1053_o_lugar_da_pagina_na_folha_tem_a_impressao_dele(pdf):
    """Mover, a folha escolhida e as margens não mudam a impressão da página pronta (não refazem o filtro), mas mudam
    a da composição."""
    from core import motor_da_pagina as M

    projeto = _projeto(pdf)
    pagina = projeto.paginas[0]
    for coisa, campos in ((pagina, M.SO_DA_COMPOSICAO_NA_PAGINA), (projeto, M.SO_DA_COMPOSICAO_NO_LIVRO)):
        for campo in campos:
            antes = M.impressao_da_composicao(projeto, pagina), P.impressao_da_pagina(projeto, pagina)
            valor = getattr(coisa, campo)
            setattr(coisa, campo, {"conteudo_escala": 0.5, "conteudo_deslocamento": (0.1, 0.1),
                                   "tamanho_folha_cm": (15.0, 21.0)}.get(campo, _outro_valor(valor)))
            assert M.impressao_da_composicao(projeto, pagina) != antes[0], campo
            assert P.impressao_da_pagina(projeto, pagina) == antes[1], campo
            setattr(coisa, campo, valor)


def test_d1053_os_campos_da_lista_curta_nao_mudam_a_imagem(pdf):
    """A prova de que cada campo de fora está fora com razão: mudado, a página desenhada é a mesma."""
    from core import analise
    from core import motor_da_pagina as M
    from core.pdf_io import abrir_pdf

    projeto = _projeto(pdf, PRETO_E_BRANCO)
    doc = abrir_pdf(pdf)
    valores = {"alertas": [analise.EM_BRANCO], "alertas_aceitos": [analise.EM_BRANCO], "observacoes": ["x"],
               "metades_guardadas": None, "linha_a_mao": None, "guias": [], "ordem_do_automatico": ["cortar"]}
    try:
        de_antes, _ = P.renderizar_pagina(doc, copy.deepcopy(projeto), copy.deepcopy(projeto.paginas[0]), dpi=300)
        for onde, lista in (("pagina", M.NAO_MUDA_NA_PAGINA), ("folha", M.NAO_MUDA_NA_FOLHA),
                            ("livro", M.NAO_MUDA_NO_LIVRO)):
            copia = copy.deepcopy(projeto)
            coisa = {"pagina": copia.paginas[0], "folha": copia.folhas[0], "livro": copia}[onde]
            for campo in lista:
                if campo in ("folhas", "paginas", "indice"):
                    continue
                setattr(coisa, campo, valores.get(campo, _outro_valor(getattr(coisa, campo))))
            agora, _ = P.renderizar_pagina(doc, copia, copia.paginas[0], dpi=300)
            assert np.array_equal(agora, de_antes), f"algum campo da lista curta ({onde}) muda a imagem"
    finally:
        doc.close()


def test_d1053_o_tamanho_do_livro_entra_na_impressao(pdf):
    """Com "cortar seguindo o conteúdo", o corte de uma página depende das outras: enquanto falta medir alguma, e
    quando a medida acaba, a impressão é outra."""
    from core.pdf_io import abrir_pdf

    projeto = _projeto(pdf)
    assert P.o_tamanho_do_livro_de_agora(projeto) == ""
    projeto.cortar_pelo_conteudo = True
    P._TAMANHOS.clear()
    P._GEOMETRIAS.clear()
    assert P.o_tamanho_do_livro_de_agora(projeto) == "medindo"
    doc = abrir_pdf(pdf)
    try:
        P.medir_conteudo_do_livro(projeto, doc)
    finally:
        doc.close()
    medido = P.o_tamanho_do_livro_de_agora(projeto)
    assert medido not in ("", "medindo")
    pagina = projeto.paginas[0]
    assert P.impressao_da_pagina(projeto, pagina, medido) != P.impressao_da_pagina(projeto, pagina, "medindo")


# --- 4. o que o desenho anota ---------------------------------------------------------------------------

def test_d1053_o_que_o_desenho_anota_so_entra_onde_a_pessoa_nao_mexeu():
    """A fotografia: o desenho escreve na cópia; a página de verdade recebe o que ele achou, menos no campo que a
    pessoa mudou no meio."""
    from core import motor_da_pagina as M

    projeto = Projeto(caminho_entrada="x.pdf")
    projeto.folhas = [ConfigFolha(indice=0)]
    projeto.paginas = [ConfigPagina(indice=0, folha=0, revisada=True)]
    de_verdade = projeto.paginas[0]
    foto = M.Fotografia(projeto, 0)
    achada = Selecao()
    achada.acrescentar(retangulo(0.1, 0.1, 0.5, 0.5, tipo=GRAVURA, origem="automatico"))
    with M.anotando(foto.pagina, foto.folha) as anotado:
        foto.pagina.guardar_selecao(achada, provisoria=False)
        foto.pagina.alertas.insert(0, "aviso novo")
        foto.pagina.revisada = False
        foto.pagina.forca_preto = 85
    assert de_verdade.selecao == [] and de_verdade.alertas == [] and de_verdade.revisada, "a página viva foi mexida"
    de_verdade.forca_preto = 60                                   # a pessoa mexeu no meio
    anotado.deixou.por_em(de_verdade, projeto.folhas[0])
    assert de_verdade.selecao == achada.para_lista()
    assert de_verdade.alertas == ["aviso novo"] and not de_verdade.revisada
    assert de_verdade.forca_preto == 60, "o que a pessoa escolheu foi trocado"
    # o desfazer devolve os avisos de antes da medida: o aviso do desenho volta
    de_verdade.alertas, de_verdade.revisada = [], True
    anotado.deixou.repor_avisos(de_verdade, projeto.folhas[0])
    assert de_verdade.alertas == ["aviso novo"] and not de_verdade.revisada
