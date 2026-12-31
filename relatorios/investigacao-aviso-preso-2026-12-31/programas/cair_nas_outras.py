"""cair_nas_outras.py: a ordem F (o desenho inteiro cai depois do clique) em cada janela com o aviso.

Em cada uma: a falha posta, o aviso, o clique com o botão aceso, e o desenho seguinte da página 1 cai inteiro (MemoryError de mentira ao
abrir o PDF, fora das três tentativas). Depois a ferramenta e o PDF funcionam. Anota: o aviso continua? o botão está aceso? clicar de novo
resolve? ir para a página 3 e voltar resolve? Roda com cair_nas_outras.sh.
"""
import json
import time
from pathlib import Path

import pytest
from PySide6.QtCore import QCoreApplication, Qt
from PySide6.QtWidgets import QPushButton

from core.filtros import PRETO_E_BRANCO
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401
from tests.test_decisoes_d1188_ferramenta_que_falha import (  # noqa: F401
    _abrir, _assentar, _avisos_de, _com_a_falha, _esperar, _sem_memorias, falhar, ligeiro)
from tests.test_motor_da_previa import pdf  # noqa: F401

AQUI = Path(__file__).resolve().parent.parent


O_PDF_SUMIU = "tela de conferir, com o arquivo do livro tirado do lugar de verdade"


def _passar(segundos: float) -> None:
    fim = time.monotonic() + segundos
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        time.sleep(0.005)


@pytest.mark.parametrize("qual", ["tela de conferir", "Duas lado a lado", "tela cheia dos filtros", "Ver de perto",
                                  "Ver de perto, comparando", "depois do Automático", O_PDF_SUMIU])
def test_cair(janela, pdf, tmp_path, falhar, ligeiro, monkeypatch, qual):  # noqa: F811
    import ui.tarefas as T
    from core import automatico as A
    from ui.tela_ampliada import TelaAmpliada
    from ui.tela_conferir import DUAS
    from ui.widgets.filtros_tela_cheia import FiltrosEmTelaCheia

    assert (AQUI / "_tmp" / "programa") in Path(T.__file__).resolve().parents
    if qual == "depois do Automático":
        tela = _abrir(janela, pdf, tmp_path)
        erro = falhar("filtro_inteiro")
        _sem_memorias()
        onde = janela.abrir_o_automatico()
        onde.radios_de_filtro[PRETO_E_BRANCO].click()
        item = onde.lista.item_da_etapa(A.LIMPAR)
        if item.checkState() != Qt.Checked:
            item.setCheckState(Qt.Checked)
        _esperar(lambda: any("Preto e branco" in a[0] for a in _avisos_de(onde)), "o aviso", 120)
    else:
        tela, erro = _com_a_falha(janela, pdf, tmp_path, falhar)
        if qual == "Duas lado a lado":
            tela.definir_mostrar(DUAS)
        onde = {"tela cheia dos filtros": lambda: FiltrosEmTelaCheia(tela, parent=janela),
                "Ver de perto": lambda: TelaAmpliada(tela, parent=janela),
                "Ver de perto, comparando": lambda: TelaAmpliada(tela, parent=janela)}.get(qual, lambda: tela)()
        if onde is not tela:
            onde.show()
            onde.move(-3000, -3000)
        if qual == "Ver de perto, comparando":
            onde.botao_comparar.click()
        _assentar(tela)
    _esperar(lambda: _avisos_de(onde) and _avisos_de(onde)[0][2].isEnabled(), "o botão acender", 60)

    caiu = []
    abrir = T.abrir_pdf

    def abrir_pdf(*a, **k):
        import sys
        de = sys._getframe(1).f_locals
        pedido, tarefa = de.get("pedido"), de.get("self")
        da_pagina = getattr(pedido, "tipo", None) == "pagina" and pedido.indice == 0
        if not caiu and (da_pagina or type(tarefa).__name__ == "TarefaPreviaDoAutomatico"):
            caiu.append(1)
            raise MemoryError("de mentira: ao abrir o PDF")
        return abrir(*a, **k)
    livro = tmp_path / "livro.pdf"
    if qual == O_PDF_SUMIU:                 # sem peça de mentira: como o pen drive que saiu
        from core.paginas_em_outro_processo import soltar_livro

        soltar_livro(str(livro))
        livro.rename(tmp_path / "fora.pdf")
    else:
        monkeypatch.setattr(T, "abrir_pdf", abrir_pdf)

    erro.passou()
    _avisos_de(onde)[0][2].click()
    _passar(6)

    def estado():
        avisos = _avisos_de(onde)
        _assentar(tela)
        return "sem aviso" if not avisos else f"aviso à vista, botão {'aceso' if avisos[0][2].isEnabled() else 'apagado'}"
    dados = {"janela": qual, "o desenho caiu": bool(caiu), "6 s depois do clique": estado()}
    if qual == O_PDF_SUMIU:
        import historico

        registro = [p.read_text(encoding="utf-8", errors="replace") for p in Path(historico.pasta_de_dados()).rglob("erros.log")]
        dados["o que ficou no registro de erros"] = [x[:160] for t in registro for x in t.splitlines() if "ErroPDF" in x][-1:]
        dados["o desenho caiu"] = bool(dados["o que ficou no registro de erros"])
        (tmp_path / "fora.pdf").rename(livro)
    for botao in [a[2] for a in _avisos_de(onde)][:1]:
        botao.click()
        _passar(6)
        dados["clicando de novo"] = estado()
    if _avisos_de(onde):
        ir = getattr(onde, "_navegar", None)
        if ir is not None:
            ir(1), _passar(3), ir(-1)
        else:
            tela.ir_para_pagina(2), _passar(3), tela.ir_para_pagina(0)
        _passar(6)
        dados["indo a outra página e voltando"] = estado()
    if onde is not tela and qual != "depois do Automático":
        onde.close()
    with open(AQUI / "provas" / "ordem-F-em-cada-janela.txt", "a", encoding="utf-8") as f:
        f.write(json.dumps(dados, ensure_ascii=False) + "\n")
