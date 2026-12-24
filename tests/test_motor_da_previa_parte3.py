"""Motor da prévia, terceira parte: as miniaturas, "Todas as páginas", a guarda no disco e as vizinhas (D-1041, D-1043,
D-1045, D-1046, D-1048, D-1051, D-1053, D-065, D-649, D-1124, D-1125, D-1126; plano em
relatorios/motor-da-previa-2026-12-12/plano.md, "Terceira parte"; ordem em
relatorios/motor-da-previa-parte3-2026-12-23/ORDEM.md).

OS DEFEITOS (teste do Samuel de 21/12/2026, livro "Na escola de Jesus", 199 páginas; Lista de bugs):
  - "Demora muito para carregar as paginas no todas as paginas - mais de 3 minutos e ainda não carregou". A causa
    (ONDE-PAREI, item 1): a grade guarda no máximo 120 folhas e joga fora cada folha que chega depois da 120ª, porque
    ela é sempre a mais longe da página da vez; as páginas além da 120ª nunca aparecem.
  - "após ter aplicado o filtro do magico pro na pagina 12 e 13 no todas as paginas do automatico não aparece o filtro
    aplicado". A tira e a grade mostravam a folha como veio (lugares 16 e 17 do levantamento de 12/12).

O QUE ESTES TESTES COBRAM (cada um com a janela de verdade, escondida, e o PDF de verdade, core/pipeline.processar):
  1. a miniatura da tira e a figurinha de "Todas as páginas" (pelo "ver todas" e pelo "escolher páginas..." do
     Automático) são a página do PDF reduzida ao tamanho delas, ponto por ponto (EXATA), no filtro, no girar e no
     mover (o corte, o endireitar e o dividir ficam no programa da prova, nas páginas do gabarito, como na primeira
     parte: relatorios/motor-da-previa-parte3-2026-12-23/parte3/);
  2. o caso dele: Mágico pro nas páginas 12 e 13, e "Todas as páginas" pelo "escolher páginas..." mostra as duas com o
     filtro;
  3. num livro de mais de 120 folhas, "Todas as páginas" mostra todas as que estão à vista (nenhuma fica cinza);
  4. reabrir o livro mostra a página pronta tirada do disco, sem desenhar de novo, e ela é a mesma.
No código de partida (`c17c0c0d`) os "tem que barrar" falham por uma conferência que diz a página e a diferença.

COMO SE COMPARA: a página do PDF é reduzida ao tamanho da imagem posta no quadro (cv2.resize com INTER_AREA, a conta de
core/motor_da_pagina.diminuir) e as duas têm de ser iguais ponto por ponto. A imagem do quadro é a que a tira e a grade
receberam (o QPixmap guardado), não a pintura na tela (que o Qt ainda encaixa no quadrinho).

Arriscado: afrouxar a comparação (o teste deixaria de pegar a folha crua, que a olho é parecida no Original); comparar
com um desenho feito pelo próprio teste em vez do PDF de verdade.
"""

from __future__ import annotations

import time

import cv2
import numpy as np
import pytest

pytest.importorskip("PySide6")
pytest.importorskip("fitz")

from PySide6.QtCore import QCoreApplication  # noqa: E402

from core import pipeline as P  # noqa: E402
from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO  # noqa: E402
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401, E402 - fixtures
from tests.test_motor_da_previa import _paginas_do_pdf, pdf  # noqa: F401, E402 - ajuda e fixture
from tests.test_motor_da_previa_na_tela import _numpy, tela  # noqa: F401, E402 - ajuda e fixture

LIMITE_S = 240.0
DIFERENTE = 48                 # tons (de 255): acima disto o ponto conta como "bem diferente"


# --- as ajudas ------------------------------------------------------------------------------------------------

def _esperar(condicao, motivo: str, segundos: float = LIMITE_S) -> None:
    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        if condicao():
            return
        time.sleep(0.005)
    raise AssertionError(f"não chegou a tempo: {motivo}")


def _parado(tela) -> bool:
    """Nada sendo desenhado: nem a fila da tela (páginas, cartões, miniaturas), nem a tira, nem a grade."""
    previas = tela.previas
    return (not previas._pedidas and previas._pool.activeThreadCount() == 0
            and tela.tira._pool.activeThreadCount() == 0 and tela.todas._pool.activeThreadCount() == 0)


def _assentar(tela, motivo: str = "a tela parar") -> None:
    calma = 0

    def calmo():
        nonlocal calma
        calma = calma + 1 if _parado(tela) else 0
        return calma > 12

    _esperar(calmo, motivo)


def _bgr(img: np.ndarray) -> np.ndarray:
    return img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


def _diferenca(nome: str, da_tela, do_pdf: np.ndarray) -> str | None:
    """None se a imagem do quadro é a página do PDF reduzida ao tamanho dela; senão a frase com a diferença."""
    if da_tela is None:
        return f"{nome}: o quadro ficou cinza (nenhuma imagem)"
    da_tela = _bgr(da_tela)
    reduzida = _bgr(cv2.resize(do_pdf, (da_tela.shape[1], da_tela.shape[0]), interpolation=cv2.INTER_AREA))
    diferenca = np.abs(da_tela.astype(np.int16) - reduzida.astype(np.int16))
    if not diferenca.any():
        return None
    fora = float((diferenca.max(axis=2) > DIFERENTE).mean())
    return (f"{nome}: não é a página do PDF ({100 * fora:.2f}% dos pontos com mais de {DIFERENTE} tons de diferença; "
            f"diferença média de {float(diferenca.mean()):.2f} tons em 255)")


def _da_tira(tela, indice: int):
    """A imagem posta na miniatura `indice` da tira (None: cinza)."""
    pix = tela.tira._miniaturas[indice]._pixmap
    return None if pix is None or pix.isNull() else _numpy(pix)


def _da_grade(tela, indice: int):
    """A imagem posta no quadro da página `indice` de "Todas as páginas" (None: cinza)."""
    for quadro in tela.todas.quadros:
        for n, item in enumerate(quadro.itens):
            if item.indice == indice:
                pix = quadro.pixmaps[n]
                return None if pix is None or pix.isNull() else _numpy(pix)
    raise AssertionError(f"a página {indice + 1} não está na grade")


def _conferir(erros: list) -> None:
    erros = [e for e in erros if e]
    assert not erros, "\n".join(erros)


def _no_pdf(tela, tmp_path, monkeypatch) -> list[np.ndarray]:
    """As páginas do PDF de verdade do livro como ele está agora (as imagens entregues ao escritor do PDF)."""
    return _paginas_do_pdf(tela.projeto, tmp_path / "prova.pdf", monkeypatch)


def _mudar(tela, caso: str) -> str:
    """Faz na página 1 o que o Kaique faria em cada caso; devolve o caminho dito com as palavras da tela."""
    from core import girar

    if caso == PRETO_E_BRANCO:
        tela._escolher_filtro(PRETO_E_BRANCO)
        return "Preto e branco escolhido na página 1"
    if caso == MAGICO_PRO:
        tela._escolher_filtro(MAGICO_PRO)
        return "Mágico pro escolhido na página 1"
    if caso == "girar":
        tela.barra_girar.definir_alcance(girar.ALCANCE_ESTA)
        tela._girar_folhas(girar.GIRO_DIREITA)
        return "Melhorar, a folha 1 girada 1/4 à direita"
    if caso == "mover":
        tela.escolher_ferramenta("mover")
        _assentar(tela)
        tela._mudar_tamanho_do_conteudo(60)
        return "Melhorar, a página 1 diminuída a 60% na ferramenta Mover"
    return "Melhorar escolhido na página 1"


# --- 1. a tira e a grade são a página do PDF -------------------------------------------------------------------

CASOS = [MELHORAR, PRETO_E_BRANCO, MAGICO_PRO, "girar", "mover"]


@pytest.mark.parametrize("caso", CASOS)
def test_tem_que_barrar_a_miniatura_da_tira_e_a_pagina_do_pdf(tela, tmp_path, monkeypatch, caso):  # noqa: F811
    """Cada miniatura da tira é a página do PDF reduzida ao tamanho dela. Falha no código antigo: a tira mostrava a
    folha como veio (só a página movida passava pela prévia, e reduzida duas vezes)."""
    caminho = _mudar(tela, caso)
    _assentar(tela)
    do_pdf = _no_pdf(tela, tmp_path, monkeypatch)
    _conferir([_diferenca(f"tira, página {i + 1} ({caminho})", _da_tira(tela, i), do_pdf[i])
               for i in range(len(do_pdf))])


@pytest.mark.parametrize("caminho_da_grade", ["ver todas", "escolher páginas"])
@pytest.mark.parametrize("caso", [MAGICO_PRO, "mover"])
def test_tem_que_barrar_a_figurinha_de_todas_as_paginas_e_a_pagina_do_pdf(tela, tmp_path, monkeypatch, caso,  # noqa: F811
                                                                         caminho_da_grade):
    """Cada figurinha de "Todas as páginas", aberta pelo "ver todas" da área de trabalho e pelo "escolher páginas..."
    do Automático, é a página do PDF reduzida ao tamanho dela. Falha no código antigo: a grade mostrava a folha como
    veio."""
    caminho = _mudar(tela, caso)
    _assentar(tela)
    if caminho_da_grade == "ver todas":
        tela.miniaturas.botao_ver_todas.click()
    else:
        tela.paineis.automatico.botao_escolher.click()
    assert tela.pilha_da_tela.currentWidget() is tela.todas, "a grade não abriu"
    _assentar(tela)
    do_pdf = _no_pdf(tela, tmp_path, monkeypatch)
    _conferir([_diferenca(f"Todas as páginas ({caminho_da_grade}), página {i + 1} ({caminho})", _da_grade(tela, i),
                          do_pdf[i]) for i in range(len(do_pdf))])


# --- 2. o caso dele: o Mágico pro nas páginas 12 e 13 ------------------------------------------------------------

def _livro_pequeno(caminho, folhas: int) -> str:
    """Um livro de `folhas` folhas pequenas (2 x 2,8 polegadas a 300 DPI), cada uma com o número dela em letras e um
    papel amarelado que o filtro clareia: rápido de desenhar, diferente em cada página."""
    import fitz

    doc = fitz.open()
    for n in range(folhas):
        sorte = np.random.default_rng(7 + n)
        img = np.full((840, 600, 3), (178, 206, 222), np.uint8)
        for linha in range(9):
            cv2.putText(img, f"{n + 1}.{linha} Nihil obstat", (40, 90 + 70 * linha), cv2.FONT_HERSHEY_SIMPLEX, 0.9,
                        (52, 60, 78), 2, cv2.LINE_AA)
        img = np.clip(img.astype(np.float32) + sorte.normal(0, 5, img.shape), 0, 255).astype(np.uint8)
        ok, png = cv2.imencode(".png", img)
        assert ok
        pagina = doc.new_page(width=600 * 72 / 300, height=840 * 72 / 300)
        pagina.insert_image(pagina.rect, stream=png.tobytes())
    doc.save(str(caminho))
    doc.close()
    return str(caminho)


def _abrir_a_vista(janela, caminho: str):  # noqa: F811
    """O livro aberto do zero, com a janela de verdade mostrada fora da tela do Samuel (a plataforma escondida)."""
    janela.abrir_livro(caminho)
    janela.show()
    janela.move(-3000, -3000)
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas is not None and tela.previas.ja_pronta(0, tela._dpi_atual) is not None, "a página 1")
    return tela


def test_tem_que_barrar_o_caso_dele_magico_pro_nas_paginas_12_e_13(janela, tmp_path, monkeypatch):  # noqa: F811
    """O teste do Samuel de 21/12: o Mágico pro aplicado nas páginas 12 e 13; "Todas as páginas" pelo "escolher
    páginas..." do Automático mostra as duas com o Mágico pro, iguais ao PDF. Falha no código antigo: as duas
    apareciam sem o filtro."""
    tela = _abrir_a_vista(janela, _livro_pequeno(tmp_path / "escola.pdf", 14))
    for indice in (11, 12):
        tela.ir_para_pagina(indice)
        tela._escolher_filtro(MAGICO_PRO)
        _assentar(tela)
    tela.paineis.automatico.botao_escolher.click()
    assert tela.pilha_da_tela.currentWidget() is tela.todas, "a grade não abriu"
    _assentar(tela)
    do_pdf = _no_pdf(tela, tmp_path, monkeypatch)
    _conferir([_diferenca(f"Todas as páginas (escolher páginas), página {i + 1} (Mágico pro escolhido)",
                          _da_grade(tela, i), do_pdf[i]) for i in (11, 12)])


# --- 3. mais de 120 folhas: nenhuma figurinha à vista fica cinza --------------------------------------------------

def test_tem_que_barrar_num_livro_grande_todas_as_figurinhas_a_vista_aparecem(janela, tmp_path):  # noqa: F811
    """"Todas as páginas" num livro de 130 folhas, rolada até o fim: todas as figurinhas que estão à vista chegam.
    Falha no código antigo: a grade guardava no máximo 120 folhas e jogava fora cada uma que chegava depois da 120ª
    (a mais longe da página da vez), e as páginas 121 a 130 ficavam cinza para sempre."""
    tela = _abrir_a_vista(janela, _livro_pequeno(tmp_path / "grande.pdf", 130))
    tela.miniaturas.botao_ver_todas.click()
    assert tela.pilha_da_tela.currentWidget() is tela.todas
    barra = tela.todas.rolagem.verticalScrollBar()
    _esperar(lambda: barra.maximum() > 0, "a grade ficar maior que a janela")
    barra.setValue(barra.maximum())
    _assentar(tela)
    janela_da_grade = tela.todas.rolagem.viewport().rect()
    a_vista = [q for q in tela.todas.quadros
               if q.isVisible() and q.geometry().translated(0, -barra.value()).intersects(janela_da_grade)]
    assert a_vista, "nenhum quadro à vista"
    cinza = [q.itens[0].indice + 1 for q in a_vista if q.pixmaps[0] is None]
    assert not cinza, f"páginas à vista que ficaram cinza: {cinza}"


# --- 4. a guarda no disco ----------------------------------------------------------------------------------------

@pytest.fixture
def desenhadas(monkeypatch):
    """Cada vez que o filtro roda numa página da tela: (folha, altura). O PDF não passa por aqui nestes testes."""
    vistas = []
    de_verdade = P._filtrar

    def espiao(projeto, pagina, img, *a, **k):
        vistas.append((pagina.folha, img.shape[0]))
        return de_verdade(projeto, pagina, img, *a, **k)

    monkeypatch.setattr(P, "_filtrar", espiao)
    return vistas


def test_tem_que_barrar_reabrir_o_livro_mostra_a_pagina_pronta_sem_desenhar(janela, pdf, tmp_path, desenhadas):  # noqa: F811
    """Fechar e reabrir o livro: a página 1 aparece já pronta, tirada do disco, sem o filtro rodar de novo, e é a mesma
    imagem de antes. Falha no código antigo: ao reabrir, toda página era desenhada de novo."""
    livro = tmp_path / "livro.pdf"
    livro.write_bytes(open(pdf, "rb").read())
    tela = _abrir_a_vista(janela, str(livro))
    tela._escolher_filtro(MELHORAR)
    _assentar(tela)
    antes = tela.previas.ja_pronta(0, tela._dpi_atual).copy()
    real_antes = tela.previas.em_tamanho_real(0, pedir=False).copy()
    janela._salvar_agora()
    desenhadas.clear()
    janela.abrir_livro(str(livro))                       # reabrir: nada na memória
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas.ja_pronta(0, tela._dpi_atual) is not None, "a página 1 depois de reabrir")
    da_pagina = [d for d in desenhadas if d[0] == 0]
    assert not da_pagina, f"a página 1 foi desenhada de novo ao reabrir ({len(da_pagina)} vezes)"
    assert np.array_equal(tela.previas.ja_pronta(0, tela._dpi_atual), antes), "a página tirada do disco é outra"
    assert np.array_equal(tela.previas.em_tamanho_real(0, pedir=False), real_antes), \
        "a de tamanho real tirada do disco é outra"


def test_d1053_depois_de_cada_mudanca_a_pagina_e_a_do_estado_novo(janela, pdf, tmp_path, monkeypatch):  # noqa: F811
    """Com a guarda no disco ligada, depois de cada mudança (filtro, girar, mover, desfazer, refazer, voltar no
    Histórico) e de reabrir o livro, a página grande é a do PDF do estado de agora: nunca uma guardada de outro
    estado."""
    from core import girar

    livro = tmp_path / "livro.pdf"
    livro.write_bytes(open(pdf, "rb").read())
    tela = _abrir_a_vista(janela, str(livro))
    passos = [
        ("Mágico pro", lambda t: t._escolher_filtro(MAGICO_PRO)),
        ("girar", lambda t: (t.barra_girar.definir_alcance(girar.ALCANCE_ESTA), t._girar_folhas(girar.GIRO_DIREITA))),
        ("desfazer", lambda t: t.desfazer()),
        ("refazer", lambda t: t.refazer()),
        ("voltar no Histórico", lambda t: t._voltar_no_historico(0)),
    ]
    for nome, passo in passos:
        passo(tela)
        _assentar(tela)
        janela._salvar_agora()
        janela.abrir_livro(str(livro))
        tela = janela.tela_conferir
        _esperar(lambda: tela.previas.ja_pronta(0, tela._dpi_atual) is not None, f"a página 1 depois de {nome}")
        _assentar(tela)
        do_pdf = _no_pdf(tela, tmp_path, monkeypatch)[0]
        erro = _diferenca(f"página grande depois de {nome} e de reabrir", tela.previas.ja_pronta(0, tela._dpi_atual),
                          do_pdf)
        assert erro is None, erro


def test_d1048_o_pdf_nunca_e_feito_da_pagina_guardada_no_disco(janela, pdf, tmp_path, monkeypatch):  # noqa: F811
    """O PDF é feito do começo ao fim, como sempre: gerar o PDF com páginas guardadas no disco não lê nada de lá."""
    from core import paginas_guardadas

    livro = tmp_path / "livro.pdf"
    livro.write_bytes(open(pdf, "rb").read())
    tela = _abrir_a_vista(janela, str(livro))
    _assentar(tela)

    def nao_pode(*_a, **_k):
        raise AssertionError("o PDF leu uma página guardada no disco")

    monkeypatch.setattr(paginas_guardadas, "ler", nao_pode)
    assert len(_no_pdf(tela, tmp_path, monkeypatch)) == 3


# --- 5. a peça do disco (core/paginas_guardadas.py), sozinha -------------------------------------------------------

@pytest.fixture
def desenho_de_verdade(pdf):  # noqa: F811
    """A página 1 do livro de teste desenhada pelo motor (a mesma imagem do PDF) e o que o desenho anotou nela."""
    from core import motor_da_pagina
    from tests.test_motor_da_previa import _projeto

    projeto = _projeto(pdf, MAGICO_PRO)
    pagina, folha = projeto.paginas[0], projeto.folhas[0]
    doc = P.abrir_pdf(pdf)
    try:
        with motor_da_pagina.anotando(pagina, folha) as anotado:
            img, _ = P.renderizar_pagina(doc, projeto, pagina, dpi=projeto.qualidade_dpi)
    finally:
        doc.close()
    return projeto, img, anotado.deixou


def test_d065_a_pagina_tirada_do_disco_e_identica_a_desenhada(desenho_de_verdade):
    """A página guardada volta idêntica, ponto por ponto, com o que o desenho anotou."""
    from core import paginas_guardadas as G

    projeto, img, deixou = desenho_de_verdade
    impressao = P.impressao_da_pagina(projeto, projeto.paginas[0])
    pasta = G.pasta_do_livro("livro de teste")
    assert G.gravar(pasta, impressao, img, deixou)
    lida = G.ler(pasta, impressao)
    assert lida is not None and np.array_equal(lida.imagem, img) and lida.imagem.dtype == img.dtype
    assert vars(lida.deixou._pagina) == vars(deixou._pagina)
    assert G.ler(pasta, impressao + "outra") is None, "outra impressão digital usou o guardado"


def test_d065_outra_versao_do_programa_nao_usa_o_guardado(desenho_de_verdade, monkeypatch):
    """A página guardada por outra versão do programa não é usada (a marca do programa entra no nome e no cabeçalho)."""
    from core import paginas_guardadas as G

    projeto, img, deixou = desenho_de_verdade
    impressao = P.impressao_da_pagina(projeto, projeto.paginas[0])
    pasta = G.pasta_do_livro("livro de teste")
    assert G.gravar(pasta, impressao, img, deixou)
    monkeypatch.setattr(G, "_MARCA_DO_PROGRAMA", G.marca_do_programa() + ";outra")
    assert G.ler(pasta, impressao) is None


def test_d065_no_codigo_a_marca_do_programa_muda_com_o_codigo_que_desenha():
    """Rodando pelo código, a marca leva a soma de core/ e modelos.py: um filtro mudado sem mudar o número da versão
    não usa as páginas guardadas antes."""
    from core import paginas_guardadas as G

    assert "versao=" in G.marca_do_programa() and "codigo=" in G.marca_do_programa()


def test_d065_o_limite_tira_as_mais_antigas_primeiro(desenho_de_verdade, tmp_path, monkeypatch):
    """Passando do limite (de todos os livros juntos), saem as páginas usadas há mais tempo; ler uma página conta
    como usar."""
    import os

    from core import paginas_guardadas as G

    monkeypatch.setattr(G, "raiz", lambda: tmp_path / "paginas-prontas")      # só as páginas deste teste

    projeto, img, deixou = desenho_de_verdade
    pequena = cv2.resize(img, (img.shape[1] // 4, img.shape[0] // 4), interpolation=cv2.INTER_AREA)
    guardadas = []
    for n, livro in enumerate(["livro A", "livro A", "livro B", "livro B"]):
        pasta = G.pasta_do_livro(livro)
        assert G.gravar(pasta, f"pagina {n}", pequena, None)
        arquivo = G._arquivo(pasta, f"pagina {n}")
        os.utime(arquivo, (1_000_000 + n * 10, 1_000_000 + n * 10))      # a 0 é a mais antiga
        guardadas.append((pasta, f"pagina {n}", arquivo))
    assert G.ler(*guardadas[0][:2]) is not None              # a 0 foi usada agora: passa a ser a mais nova
    tamanho = guardadas[0][2].stat().st_size
    sobrou = G.enxugar(limite=2 * tamanho + tamanho // 2)
    ficaram = [n for n, (_p, _i, arquivo) in enumerate(guardadas) if arquivo.exists()]
    assert ficaram == [0, 3], f"ficaram as páginas {ficaram}"
    assert sobrou <= 2 * tamanho + tamanho // 2


# --- 6. as vizinhas ------------------------------------------------------------------------------------------------

def test_tem_que_barrar_d065_a_pagina_anterior_ja_esta_pronta_ao_voltar(janela, pdf, tmp_path):  # noqa: F811
    """Na página 2, depois de ela ficar pronta, o programa adianta por trás a seguinte E a anterior: voltar para a 1 ou
    passar para a 3 mostra a página pronta na hora, sem a bolinha. Falha no código antigo: só as seguintes eram
    adiantadas, e voltar para a anterior (longe dela) pedia um desenho novo."""
    livro = tmp_path / "livro.pdf"
    livro.write_bytes(open(pdf, "rb").read())
    tela = _abrir_a_vista(janela, str(livro))
    tela._escolher_filtro(MELHORAR)              # a página 1 muda: a imagem dela de antes não serve mais
    _assentar(tela)
    tela.ir_para_pagina(1)
    tela.previas._cache.clear()                  # nada guardado na memória: só o que for adiantado agora
    tela.previas._em_tamanho_real.clear()
    tela.atualizar()
    _assentar(tela)
    for vizinha in (0, 2):
        assert tela.previas.ja_pronta(vizinha, tela._dpi_atual) is not None, \
            f"a página {vizinha + 1}, vizinha da 2, não foi adiantada"
    tela.ir_para_pagina(0)
    assert not tela.previas.medida_pendente(0), "voltar para a página 1 pediu um desenho novo (a bolinha)"


# --- 7. as falhas do disco, de verdade (D-767: nada de peça de mentira para provar que funciona) -------------------

def _nenhuma_caixa_na_tela() -> list:
    """As caixas e janelinhas abertas (o programa não pode mostrar nenhuma por causa do disco)."""
    from PySide6.QtWidgets import QApplication, QDialog, QMessageBox

    return [w for w in QApplication.topLevelWidgets()
            if w.isVisible() and isinstance(w, (QDialog, QMessageBox))]


def _abrir_e_guardar(janela, pdf, tmp_path):  # noqa: F811
    """O livro aberto do zero na página 1 (Melhorar escolhido), com a página pronta já guardada no disco."""
    from core import paginas_guardadas as G

    livro = tmp_path / "livro.pdf"
    livro.write_bytes(open(pdf, "rb").read())
    tela = _abrir_a_vista(janela, str(livro))
    tela._escolher_filtro(MELHORAR)
    _assentar(tela)
    janela._salvar_agora()
    assert G.esperar_gravacoes(60), "a fila do gravador não esvaziou"      # o gravador grava num fio próprio
    pasta = tela.previas.pasta_do_disco
    assert pasta is not None and list(pasta.glob("*" + G.EXTENSAO)), "nada foi guardado no disco"
    return livro, pasta


def _reabrir_e_conferir(janela, livro, tmp_path, monkeypatch, desenhadas, nome: str):  # noqa: F811
    desenhadas.clear()
    janela.abrir_livro(str(livro))
    tela = janela.tela_conferir
    _esperar(lambda: tela.previas.ja_pronta(0, tela._dpi_atual) is not None, f"a página 1 ({nome})")
    _assentar(tela)
    erro = _diferenca(f"página 1 depois de reabrir ({nome})", tela.previas.ja_pronta(0, tela._dpi_atual),
                      _no_pdf(tela, tmp_path, monkeypatch)[0])
    assert erro is None, erro
    assert not _nenhuma_caixa_na_tela(), "apareceu uma caixa na tela"
    return tela


@pytest.mark.parametrize("estrago", ["bytes trocados no meio", "cortado pela metade", "lixo"])
def test_d065_arquivo_estragado_a_pagina_e_desenhada_de_novo_e_sai_certa(janela, pdf, tmp_path, monkeypatch,  # noqa: F811
                                                                       desenhadas, estrago):
    """Os arquivos da página guardada estragados de verdade, no disco: ao reabrir, o programa não usa o estragado,
    desenha a página de novo, mostra a certa (a do PDF) e segue, sem caixa na tela; o arquivo estragado sai."""
    from core import paginas_guardadas as G

    livro, pasta = _abrir_e_guardar(janela, pdf, tmp_path)
    arquivos = list(pasta.glob("*" + G.EXTENSAO))
    for arquivo in arquivos:
        dados = bytearray(arquivo.read_bytes())
        if estrago == "bytes trocados no meio":
            meio = len(dados) // 2
            dados[meio:meio + 64] = bytes(255 - b for b in dados[meio:meio + 64])
        elif estrago == "cortado pela metade":
            dados = dados[:len(dados) // 2]
        else:
            dados = bytearray(np.random.default_rng(3).integers(0, 256, 5000, dtype=np.uint8).tobytes())
        arquivo.write_bytes(bytes(dados))
    _reabrir_e_conferir(janela, livro, tmp_path, monkeypatch, desenhadas, estrago)
    assert [d for d in desenhadas if d[0] == 0], "a página 1 não foi desenhada de novo"


def _negar_gravar(pasta) -> None:
    """Tira de verdade a licença de gravar na pasta (regra de acesso do Windows, para a pessoa que roda)."""
    import os
    import subprocess

    usuario = os.environ.get("USERNAME", "")
    subprocess.run(["icacls", str(pasta), "/deny", f"{usuario}:(OI)(CI)(W,D,DC)"], check=True,
                   capture_output=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def _devolver_a_licenca(pasta) -> None:
    import os
    import subprocess

    subprocess.run(["icacls", str(pasta), "/remove:d", os.environ.get("USERNAME", "")], check=False,
                   capture_output=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def test_d065_pasta_sem_licenca_de_gravar_a_pagina_aparece_e_nada_trava(janela, pdf, tmp_path, monkeypatch,  # noqa: F811
                                                                      desenhadas):
    """A pasta das páginas guardadas sem licença de gravar (de verdade, pelo Windows): o livro abre, a página é
    desenhada e mostrada certa, nada fica guardado, nada sobra pela metade, e nenhuma caixa aparece."""
    import sys

    from core import paginas_guardadas as G

    if sys.platform != "win32":
        pytest.skip("a licença de gravar é a do Windows")
    livro = tmp_path / "livro.pdf"
    livro.write_bytes(open(pdf, "rb").read())
    janela.abrir_livro(str(livro))
    pasta = janela.tela_conferir.previas.pasta_do_disco
    janela.tela_conferir.previas.parar()
    for arquivo in pasta.glob("*"):
        arquivo.unlink()
    pasta.mkdir(parents=True, exist_ok=True)
    _negar_gravar(pasta)
    try:
        with pytest.raises(PermissionError):
            (pasta / "experimente.tmp").write_bytes(b"x")            # a licença foi mesmo tirada
        tela = _reabrir_e_conferir(janela, livro, tmp_path, monkeypatch, desenhadas, "sem licença de gravar")
        assert [d for d in desenhadas if d[0] == 0], "a página 1 não foi desenhada"
        tela.previas.parar()
        assert not list(pasta.glob("*")), "algo foi gravado (ou sobrou pela metade) na pasta sem licença"
    finally:
        _devolver_a_licenca(pasta)


def test_d065_guardado_so_de_leitura_fica_inteiro_e_a_gravacao_nova_falha_sem_travar(desenho_de_verdade, tmp_path,
                                                                                    monkeypatch):
    """O arquivo guardado com o atributo "só leitura" (de verdade, no disco): ler continua dando a página; gravar por
    cima falha (o Windows não deixa trocar), devolve False sem levantar, não deixa nada pela metade, e o de antes
    continua inteiro."""
    import os
    import stat

    from core import paginas_guardadas as G

    monkeypatch.setattr(G, "raiz", lambda: tmp_path / "paginas-prontas")
    projeto, img, deixou = desenho_de_verdade
    pasta = G.pasta_do_livro("livro")
    assert G.gravar(pasta, "a pagina", img, deixou)
    arquivo = G._arquivo(pasta, "a pagina")
    antes = arquivo.read_bytes()
    os.chmod(arquivo, stat.S_IREAD)
    try:
        assert G.ler(pasta, "a pagina") is not None
        outra = np.full_like(img, 200)
        assert G.gravar(pasta, "a pagina", outra, None) is False
        assert arquivo.read_bytes() == antes, "o guardado de antes mudou"
        assert not list(pasta.glob("*.tmp")), "sobrou um arquivo pela metade"
    finally:
        os.chmod(arquivo, stat.S_IREAD | stat.S_IWRITE)


def test_d065_disco_cheio_peca_de_mentira_so_a_logica(desenho_de_verdade, tmp_path, monkeypatch):
    """PEÇA DE MENTIRA (só a lógica em volta; não prova o disco cheio de verdade, que pede uma unidade pequena criada
    com licença de administrador - ressalva da entrega): o arquivo que falha no meio da gravação com "não há espaço"
    deixa gravar devolver False, sem levantar, sem nada pela metade, e o guardado de antes inteiro."""
    import builtins
    import errno

    from core import paginas_guardadas as G

    monkeypatch.setattr(G, "raiz", lambda: tmp_path / "paginas-prontas")
    projeto, img, deixou = desenho_de_verdade
    pasta = G.pasta_do_livro("livro")
    assert G.gravar(pasta, "a pagina", img, deixou)
    antes = G._arquivo(pasta, "a pagina").read_bytes()
    abrir = builtins.open

    class _Cheio:
        def __init__(self, f):
            self.f = f

        def write(self, dados):
            self.f.write(dados[:len(dados) // 3])
            raise OSError(errno.ENOSPC, "No space left on device")

        def __enter__(self):
            return self

        def __exit__(self, *a):
            self.f.close()
            return False

    def abrir_cheio(caminho, modo="r", *a, **k):
        f = abrir(caminho, modo, *a, **k)
        return _Cheio(f) if str(caminho).endswith(".tmp") else f

    monkeypatch.setattr(builtins, "open", abrir_cheio)
    assert G.gravar(pasta, "a pagina", np.full_like(img, 200), None) is False
    monkeypatch.setattr(builtins, "open", abrir)
    assert G._arquivo(pasta, "a pagina").read_bytes() == antes
    assert not list(pasta.glob("*.tmp"))



def test_d065_a_gravacao_no_disco_nao_ocupa_o_lugar_do_desenho(desenho_de_verdade, tmp_path, monkeypatch):
    """A página desenhada vai para a fila do gravador (um fio só, por trás) e quem pediu volta na hora: a gravação não
    ocupa o lugar do desenho seguinte (achado da rodada do GitHub de 24/12). Fila cheia: fica sem guardar, sem travar.
    Fechar o livro espera a fila (esperar_gravacoes) e a página está no disco, idêntica."""
    import threading

    from core import paginas_guardadas as G

    monkeypatch.setattr(G, "raiz", lambda: tmp_path / "paginas-prontas")
    projeto, img, deixou = desenho_de_verdade
    pasta = G.pasta_do_livro("livro")
    segura = threading.Event()
    gravar_de_verdade = G.gravar

    def gravar_devagar(*a, **k):                     # o gravador fica preso até o teste soltar
        segura.wait(30)
        return gravar_de_verdade(*a, **k)

    monkeypatch.setattr(G, "gravar", gravar_devagar)
    assert G.gravar_por_tras(pasta, "pagina 0", img, deixou)            # volta na hora, com o gravador preso
    for n in range(1, G.MAXIMO_NA_FILA + 1):
        G.gravar_por_tras(pasta, f"pagina {n}", img, deixou)
    assert not G.gravar_por_tras(pasta, "uma a mais", img, deixou), "a fila não tem limite"
    segura.set()
    assert G.esperar_gravacoes(60)
    lida = G.ler(pasta, "pagina 0")
    assert lida is not None and np.array_equal(lida.imagem, img)
    assert G.ler(pasta, "uma a mais") is None


def test_d065_o_programa_espera_o_gravador_antes_de_terminar(tmp_path):
    """Ao terminar o programa (ou o processo dos testes), a fila do gravador é esperada antes de o Python desmontar os
    módulos (core/paginas_guardadas._esperar_ao_sair): a página que estava sendo gravada fica inteira no disco. Falha sem
    a espera: o fio de fundo morre no meio e o arquivo não existe (procurado em 24/12, depois de um processo de teste cair
    no GitHub com 0xC0000409; ver o ONDE-PAREI)."""
    import subprocess
    import sys
    import textwrap
    from pathlib import Path

    raiz = Path(__file__).resolve().parents[1]
    programa = textwrap.dedent(f"""
        import sys, time
        sys.path.insert(0, {str(raiz)!r})
        import numpy as np
        from core import paginas_guardadas as G
        gravar = G.gravar
        def devagar(*a, **k):
            time.sleep(1.5)                 # o gravador ainda trabalhando quando o programa acaba
            return gravar(*a, **k)
        G.gravar = devagar
        img = np.full((800, 600, 3), 200, np.uint8)
        assert G.gravar_por_tras({str(tmp_path)!r}, "a pagina", img, None)
    """)
    subprocess.run([sys.executable, "-c", programa], check=True, timeout=120, cwd=str(raiz))
    from core import paginas_guardadas as G
    arquivos = list(tmp_path.glob("*" + G.EXTENSAO))
    assert arquivos, "o programa terminou com a página na fila do gravador, e ela não foi gravada"
    assert not list(tmp_path.glob("*.tmp")), "sobrou um arquivo pela metade"
