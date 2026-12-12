"""As provas de comportamento da D-619 e da D-620 (04/11/2026), do print a-69 do Samuel
(CLAUDE.md §11, regra 4; Livro de decisões, docs/plano/DECISOES.md).

Palavras dele, no print a-69 (Cortar, Gradus Primus): "para o livro todo, não entendi essa
mensagem, elas não deveriam ser opções para se escolher, essa opção de qualidade não deveria ser
para todas as ferramentas?"

  D-619 ("1- B"): o quadro "Para o livro todo" do Propriedades continua só mostrando o que o
      Automático já fez no livro (D-051), com o título "Já feito no livro todo". O "mudar no
      Automático..." e a caixinha "Margens iguais" (D-554) ficam.
  D-620 ("2- Pode"): a "Qualidade da prévia" (Rápida / Média / Alta) foi do painel do Cortar para
      a barra de baixo. MUDOU em 12/12/2026, D-1049 ("1- Pode tirar o botão 'Qualidade da prévia'
      da barra de baixo?  pode"): a página grande é sempre a do PDF, e o botão saiu. As cinco
      provas da D-620 deram lugar à da D-1049.

Todos os testes daqui são REVERSÃO: falham no código de antes (`2329129f`, ramo
`obra-2026-10-26`). Medem o comportamento (onde a lista mora, o que fica gravado, o que muda na
prévia, o menu), não a aparência; se a barra cabe a 1366 com as letras de verdade, quem confere são os
prints da janela real (relatorios/painel-livro/).

Nada aparece na tela (tests/conftest.py). Pasta de dados própria (fixture `pasta`).
"""

from __future__ import annotations

import pytest

fitz = pytest.importorskip("fitz")
pytest.importorskip("PySide6")
pytest.importorskip("cv2")

from tests.promessas import ajudantes as aj  # noqa: E402
from tests.test_promessas import app, janela, livro, pasta, tela  # noqa: E402,F401 - fixtures


def _ferramentas():
    from ui.widgets.trilha_agrupada import (
        FERRAMENTA_CORTAR,
        FERRAMENTA_DIVIDIR,
        FERRAMENTA_ENDIREITAR,
        FERRAMENTA_FILTROS,
        FERRAMENTA_MOVER,
    )

    return (FERRAMENTA_DIVIDIR, FERRAMENTA_CORTAR, FERRAMENTA_ENDIREITAR,
            FERRAMENTA_MOVER, FERRAMENTA_FILTROS)


def _escolher(tela, ferramenta) -> None:
    tela.trilha.escolher(ferramenta)
    aj.assentar()


def _textos(widget) -> list[str]:
    from PySide6.QtWidgets import QAbstractButton, QComboBox, QLabel

    textos = [w.text() for w in widget.findChildren(QLabel) + widget.findChildren(QAbstractButton)]
    for c in widget.findChildren(QComboBox):
        textos.extend(c.itemText(i) for i in range(c.count()))
    return [t for t in textos if t]


def _na_barra_de_baixo(widget) -> bool:
    pai = widget.parentWidget()
    while pai is not None:
        if pai.objectName() == "barraDeBaixo":
            return True
        pai = pai.parentWidget()
    return False


# --- D-1049: a "Qualidade da prévia" saiu ------------------------------------------------------

def test_tem_que_barrar_d1049_a_qualidade_da_previa_nao_esta_em_nenhuma_ferramenta(app, pasta, livro):  # noqa: F811
    """D-1049 (Samuel, 12/12/2026, à pergunta "Pode tirar o botão 'Qualidade da prévia' da barra de
    baixo?": "pode"): em nenhuma ferramenta há botão, menu, título ou balão da qualidade da prévia;
    o "ajustar à tela" continua no lugar dele. A escolha gravada por uma versão de antes é ignorada,
    sem apagar o arquivo: a página é desenhada e mostrada do mesmo jeito. Falha no código antigo."""
    import configuracoes
    from PySide6.QtGui import QAction
    from PySide6.QtWidgets import QWidget
    from ui.janela_principal import JanelaPrincipal
    from ui.tela_conferir import DPI_PREVIA

    configuracoes.escrever("qualidade_previa", "alta")          # de uma versão de antes
    janela = JanelaPrincipal()
    try:
        janela.abrir_livro(str(livro))
        aj.assentar()
        tela = janela.tela_conferir
        janela.show()
        assert tela.previas.dpi_da_tela == DPI_PREVIA, "a escolha antiga ainda vale"
        for ferramenta in _ferramentas():
            _escolher(tela, ferramenta)
            textos = _textos(janela) + [w.toolTip() for w in janela.findChildren(QWidget)]
            textos += [a.text() + a.toolTip() for a in janela.findChildren(QAction)]
            assert not [x for x in textos if "ualidade da prévia" in x], ferramenta
            assert not {"Rápida", "Média", "Alta"} & set(textos), ferramenta
            assert tela.botao_ajustar_a_tela.isVisible() and _na_barra_de_baixo(tela.botao_ajustar_a_tela)
        assert configuracoes.ler("qualidade_previa") == "alta", "o arquivo de configurações foi mexido"
    finally:
        if janela.previas is not None:
            janela.previas.parar()
        janela.close()
        aj.assentar()


# --- D-619: o título "Já feito no livro todo" ------------------------------------------------

@pytest.mark.parametrize("qual", ["dividir", "cortar", "endireitar"])
def test_d619_o_quadro_do_livro_diz_ja_feito_no_livro_todo(janela, tela, qual):  # noqa: F811
    """D-619 ("1- B"): no Dividir, no Cortar e no Endireitar o quadro do livro tem o título
    "Já feito no livro todo" (em maiúsculas, como as outras partes) e não mais "Para o livro
    todo"; continua só mostrando (as linhas do que o Automático fez) com o "mudar no
    Automático..." (D-051, D-002)."""
    from PySide6.QtWidgets import QFrame, QLabel, QPushButton

    from ui.tela_conferir import ABA_ANGULO, ABA_BORDAS, ABA_CORTE
    from ui.widgets.trilha_agrupada import (
        FERRAMENTA_CORTAR,
        FERRAMENTA_DIVIDIR,
        FERRAMENTA_ENDIREITAR,
    )

    ferramenta, aba = {"dividir": (FERRAMENTA_DIVIDIR, ABA_CORTE),
                       "cortar": (FERRAMENTA_CORTAR, ABA_BORDAS),
                       "endireitar": (FERRAMENTA_ENDIREITAR, ABA_ANGULO)}[qual]
    _escolher(tela, ferramenta)
    painel = tela.propriedades_das_abas[aba]
    quadros = [q for q in painel.findChildren(QFrame) if q.objectName() == "parteDoLivro"]
    assert len(quadros) == 1
    quadro = quadros[0]
    titulos = [r.text() for r in quadro.findChildren(QLabel) if r.objectName() == "parteDoPainel"]
    assert titulos == ["JÁ FEITO NO LIVRO TODO"], titulos
    assert "PARA O LIVRO TODO" not in _textos(painel)
    botoes = [b.text() for b in quadro.findChildren(QPushButton)]
    assert botoes == ["mudar no Automático..."], "o quadro só mostra e leva ao Automático"


def test_d619_a_caixinha_margens_iguais_continua_no_quadro_do_cortar(janela, tela):  # noqa: F811
    """D-619: a caixinha "Margens iguais" (D-554) fica no quadro do Cortar, com o título novo, e
    continua mudando o valor do livro."""
    from PySide6.QtWidgets import QFrame, QLabel

    from ui.tela_conferir import ABA_BORDAS
    from ui.widgets.trilha_agrupada import FERRAMENTA_CORTAR

    _escolher(tela, FERRAMENTA_CORTAR)
    painel = tela.propriedades_das_abas[ABA_BORDAS]
    quadro = [q for q in painel.findChildren(QFrame) if q.objectName() == "parteDoLivro"][0]
    assert quadro.isAncestorOf(tela.caixa_margens_iguais)
    assert "JÁ FEITO NO LIVRO TODO" in [r.text() for r in quadro.findChildren(QLabel)]
    antes = bool(janela.projeto.margens_iguais)
    tela.caixa_margens_iguais.click()
    aj.assentar()
    assert bool(janela.projeto.margens_iguais) is (not antes)
