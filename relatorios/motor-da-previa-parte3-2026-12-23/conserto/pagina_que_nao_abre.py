"""A página 2 não abre (a folha dá erro ao ser lida do PDF; o erro é de mentira). O que a tela mostra, em 12 segundos? Só olha.
Para rodar: copiar para tests/ do código a olhar e chamar pelo pytest com -s. O que saiu está em pagina_que_nao_abre.txt."""
import time
from pathlib import Path
import pytest
from PySide6.QtCore import QCoreApplication
from core import pipeline as P
from core.pdf_io import ErroPDF
from tests.test_decisoes_9b2 import app, janela, pasta  # noqa: F401
from tests.test_motor_da_previa import pdf  # noqa: F401


@pytest.mark.parametrize("qual", ["ErroPDF", "erro qualquer"])
def test_olhar(janela, pdf, tmp_path, monkeypatch, qual):  # noqa: F811
    from PySide6.QtWidgets import QFrame
    janela.abrir_livro(pdf); janela.show(); t = janela.tela_conferir
    def viver(s):
        fim = time.monotonic() + s
        while time.monotonic() < fim:
            QCoreApplication.processEvents(); time.sleep(.01)
    viver(8)
    v, vezes = P.pagina_para_array, []
    def abrir(doc, i, *a, **k):
        if i == 1:
            vezes.append(1); raise (ErroPDF("de mentira") if qual == "ErroPDF" else RuntimeError("de mentira"))
        return v(doc, i, *a, **k)
    monkeypatch.setattr(P, "pagina_para_array", abrir)
    t.previas._cache.clear(); t.previas._em_tamanho_real.clear(); t.previas.pasta_do_disco = None
    t._ir_para(1); viver(12)
    print("RESULTADO", qual, "| tentativas de abrir", len(vezes), "| bolinha gira", t.bolinha_da_pagina.carregando,
          "| avisos na página", [f.isVisible() for f in janela.findChildren(QFrame, "avisoDaFerramenta") if f.isVisible()],
          "| alertas", t.projeto.paginas[1].alertas, "| faixa", repr(t.texto_faixa.text()))
