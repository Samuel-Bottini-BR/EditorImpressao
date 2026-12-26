"""Ajudas do conferente da terceira parte do motor da prévia (26/12/2026).

Abre o programa de verdade escondido (QT_QPA_PLATFORM=offscreen), com a pasta de dados numa pasta do rascunho, e tira de lá as
miniaturas; o PDF é o arquivo gravado de verdade, lido de volta com o PyMuPDF (a imagem que está dentro dele).

CONF_CODIGO: a pasta do programa a usar (a de antes, tirada do git, ou esta cópia). CONF_DADOS: a pasta de dados desta rodada.
"""
from __future__ import annotations

import copy
import os
import sys
import time
from pathlib import Path

CODIGO = Path(os.environ["CONF_CODIGO"]).resolve()
DADOS = Path(os.environ["CONF_DADOS"]).resolve()
assert "scratchpad" in str(DADOS), "a pasta de dados tem de ser do rascunho"
DADOS.mkdir(parents=True, exist_ok=True)
os.environ["QT_QPA_PLATFORM"] = "offscreen"
os.environ["LOCALAPPDATA"] = str(DADOS)
sys.path.insert(0, str(CODIGO))
os.chdir(CODIGO)

import cv2                                                      # noqa: E402
import fitz                                                     # noqa: E402
import numpy as np                                              # noqa: E402
from PySide6.QtCore import QCoreApplication, Qt                 # noqa: E402
from PySide6.QtGui import QImage                                # noqa: E402
from PySide6.QtWidgets import QApplication                      # noqa: E402

import projetos                                                 # noqa: E402

assert str(projetos.pasta_dos_projetos()).startswith(str(DADOS)), projetos.pasta_dos_projetos()
app = QApplication.instance() or QApplication([])


def esperar(condicao, limite=900.0, motivo=""):
    fim = time.monotonic() + limite
    while time.monotonic() < fim:
        QCoreApplication.processEvents()
        if condicao():
            return True
        time.sleep(0.005)
    raise SystemExit(f"não chegou a tempo: {motivo}")


def janela_com(livro, largura=1280, altura=800):
    from ui.janela_principal import JanelaPrincipal

    j = JanelaPrincipal()
    j.resize(largura, altura)
    j.show()
    j.abrir_livro(str(livro))
    esperar(lambda: j.tela_conferir.projeto is not None and j.tela_conferir.previas is not None, 300, "abrir")
    fundo = getattr(j, "aviso_do_fundo", None)
    if fundo is not None:
        fundo.done(0)
    return j


def parado(t):
    p = t.previas
    return (p is not None and not p._pedidas and p._pool.activeThreadCount() == 0
            and t.tira._pool.activeThreadCount() == 0 and t.todas._pool.activeThreadCount() == 0)


def assentar(t, limite=900.0, motivo=""):
    n = [0]

    def ok():
        n[0] = n[0] + 1 if parado(t) else 0
        return n[0] > 40
    esperar(ok, limite, motivo or "assentar")


def de_pix(pix):
    img = pix.toImage().convertToFormat(QImage.Format_RGB888)
    d = np.frombuffer(img.constBits(), np.uint8).reshape(img.height(), img.bytesPerLine())
    return cv2.cvtColor(d[:, :3 * img.width()].reshape(img.height(), img.width(), 3), cv2.COLOR_RGB2BGR)


def da_tira(t, i):
    return de_pix(t.tira._miniaturas[i]._pixmap)


def da_grade(t, i):
    for q in t.todas.quadros:
        for n, item in enumerate(q.itens):
            if item.indice == i:
                pix = q.pixmaps[n]
                return None if pix is None or pix.isNull() else de_pix(pix)
    return None


def pdf_de_verdade(projeto, indices, nome="prova"):
    """Grava o PDF com o programa e lê de volta, do arquivo, a imagem de cada página pedida. Devolve {índice: imagem}."""
    import core.pipeline as P

    c = copy.deepcopy(projeto)
    c.montar_cadernos = False
    for i, p in enumerate(c.paginas):
        if i not in indices:
            p.apagada = True
    c.caminho_saida = str(DADOS / f"{nome}.pdf")
    P.processar(c)
    fica = [i for i in range(len(c.paginas)) if i in indices and not c.paginas[i].apagada]
    doc = fitz.open(c.caminho_saida)
    assert doc.page_count == len(fica), (doc.page_count, fica)
    saida = {}
    for n, i in enumerate(fica):
        imgs = doc[n].get_images(full=True)
        assert len(imgs) == 1, f"página {i}: {len(imgs)} imagens"
        pm = fitz.Pixmap(doc, imgs[0][0])
        if pm.n - pm.alpha > 3 or pm.colorspace is None:
            pm = fitz.Pixmap(fitz.csRGB, pm)
        a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width * pm.n].reshape(pm.height, pm.width, pm.n)
        saida[i] = cv2.cvtColor(a, cv2.COLOR_GRAY2BGR) if pm.n == 1 else cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR)
    doc.close()
    return saida


def comparar(mini, do_pdf):
    """(diferença média em tons, a maior, % de pontos com mais de 24 tons, a página do PDF no tamanho da miniatura)."""
    red = cv2.resize(do_pdf, (mini.shape[1], mini.shape[0]), interpolation=cv2.INTER_AREA)
    d = np.abs(mini.astype(int) - red.astype(int)).max(axis=2)
    razao = abs(mini.shape[1] / mini.shape[0] - do_pdf.shape[1] / do_pdf.shape[0])
    return round(float(d.mean()), 2), int(d.max()), round(float((d > 24).mean() * 100), 2), round(razao, 3), red


def fechar(j):
    if j.previas is not None:
        j.previas.parar()
    j.close()
    QCoreApplication.processEvents()
