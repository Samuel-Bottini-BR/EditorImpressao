"""Investigacao da previa que nao acompanha o PDF (D-1041, 11/12/2026): refaz, escondido, o caso
das miniaturas (Siebmacher, 14/11: "as miniaturas não mudaram").

O que faz: copia o livro para uma pasta de rascunho, abre a janela de verdade do programa fora da
tela (QT_QPA_PLATFORM=offscreen, pasta de dados separada), vai a uma pagina, troca o filtro pelo
painel (o mesmo metodo do clique no cartao) e guarda, antes e depois: a previa grande (a imagem que
a tela mostra, que desde a D-473 e a imagem do PDF reduzida) e a miniatura da tira (a imagem que o
quadro da tira desenha). Grava os PNG e um quadro lado a lado em `prints/`.

So le o livro (copia) e grava nesta pasta. Nao muda nada do programa.
Uso: .venv\\Scripts\\python.exe relatorios\\investigacao-previa-2026-12-11\\refazer_miniaturas.py <rascunho>
"""

from __future__ import annotations

import os
import shutil
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
AQUI = Path(__file__).resolve().parent
PRINTS = AQUI / "prints"
LIVRO = Path(r"D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA TESTE"
             r"\Schön Neues Modell Buch - Johann Siebmacher.pdf")


def main() -> None:
    rascunho = Path(sys.argv[1])
    rascunho.mkdir(parents=True, exist_ok=True)
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    os.environ["LOCALAPPDATA"] = str(rascunho / "dados")
    import projetos

    (rascunho / "projetos").mkdir(exist_ok=True)
    projetos.pasta_dos_projetos = lambda: rascunho / "projetos"
    copia = rascunho / "Siebmacher.pdf"
    if not copia.exists():
        shutil.copyfile(LIVRO, copia)

    import cv2
    import numpy as np
    from PySide6.QtWidgets import QApplication

    from core import filtros
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])

    def assentar(n=6):
        for _ in range(n):
            app.processEvents()

    def esperar(cond, seg=120.0, motivo=""):
        fim = time.monotonic() + seg
        while time.monotonic() < fim:
            assentar(2)
            if cond():
                return True
            time.sleep(0.05)
        print("NAO ACONTECEU A TEMPO:", motivo)
        return False

    janela = JanelaPrincipal()
    janela.resize(1400, 860)
    janela.abrir_livro(str(copia))
    assentar(20)
    if getattr(janela, "aviso_do_fundo", None) is not None:
        janela.aviso_do_fundo.done(0)
    tela = janela.tela_conferir
    esperar(lambda: tela.projeto is not None, motivo="o livro abrir")
    PRINTS.mkdir(exist_ok=True)

    def miniatura(i):
        quadro = tela.tira._miniaturas[i]
        if quadro._pixmap is None:
            return None
        from PySide6.QtGui import QImage
        img = quadro._pixmap.toImage().convertToFormat(QImage.Format_RGB888)
        w, h = img.width(), img.height()
        ptr = img.constBits()
        arr = np.frombuffer(ptr, np.uint8, count=img.bytesPerLine() * h).reshape(h, img.bytesPerLine())
        return cv2.cvtColor(arr[:, : w * 3].reshape(h, w, 3).copy(), cv2.COLOR_RGB2BGR)

    def previa(i):
        return tela.previas.ja_pronta(i, tela._dpi_atual)

    def gravar(nome, img):
        if img is None:
            print("sem imagem:", nome)
            return
        bgr = img  # a previa ja vem em BGR (core/pdf_io); a miniatura e convertida em miniatura()
        cv2.imencode(".png", bgr)[1].tofile(str(PRINTS / f"{nome}.png"))

    def caso(i, filtro, rotulo):
        tela.ir_para_pagina(i)
        esperar(lambda: previa(i) is not None, motivo=f"previa antes p{i+1}")
        esperar(lambda: miniatura(i) is not None, motivo=f"miniatura antes p{i+1}")
        assentar(30)
        gravar(f"{rotulo}-1-previa-antes", previa(i))
        gravar(f"{rotulo}-2-miniatura-antes", miniatura(i))
        chave_antes = tela.previas.chave(i, tela._dpi_atual)
        tela._escolher_filtro(filtro)
        assentar(10)
        esperar(lambda: tela.previas.chave(i, tela._dpi_atual) != chave_antes and previa(i) is not None,
                motivo=f"previa depois p{i+1}")
        time.sleep(3)
        assentar(60)
        gravar(f"{rotulo}-3-previa-depois", previa(i))
        gravar(f"{rotulo}-4-miniatura-depois", miniatura(i))
        p = tela.projeto.paginas[i]
        print(rotulo, "pagina", i + 1, "filtro gravado:", p.filtro,
              "| miniatura como sai?", tela.miniatura_como_sai(i) is not None)

    caso(10, filtros.PRETO_E_BRANCO, "siebmacher-p11-pb")
    caso(12, filtros.TIRAR_FUNDO, "siebmacher-p13-fundo")

    if janela.previas is not None:
        janela.previas.parar()
    janela.close()
    assentar(10)
    print("feito")


if __name__ == "__main__":
    main()
