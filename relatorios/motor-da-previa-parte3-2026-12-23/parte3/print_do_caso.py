"""O print do caso do Samuel (teste de 21/12): "Na escola de Jesus", Mágico pro nas páginas 12 e 13, "Todas as
páginas" aberta pelo "escolher páginas..." do Automático. Tira, do programa de verdade e escondido (a plataforma
offscreen: nenhuma janela na tela do Samuel), a figurinha das páginas 10 a 15 e a página do PDF de verdade das 12 e 13.

Uso (da cópia de trabalho):
  python relatorios/.../parte3/print_do_caso.py --codigo <pasta do programa> --livro <cópia do pdf> --saida <pasta>
--codigo: a pasta do programa a usar (a de antes, tirada do git em _tmp/antes, ou esta cópia). Nada é gravado no livro
nem na pasta de dados de verdade (a pasta de dados vai para _tmp/). Espera cada coisa terminar (nada sendo desenhado),
com um limite; passou do limite, diz o que faltou.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import shutil
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--codigo", required=True)
    ap.add_argument("--livro", required=True)
    ap.add_argument("--saida", required=True)
    a = ap.parse_args()
    codigo = Path(a.codigo).resolve()
    sys.path.insert(0, str(codigo))
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    saida = Path(a.saida).resolve()
    saida.mkdir(parents=True, exist_ok=True)
    dados = RAIZ / "_tmp" / f"dados-print-{saida.name}"
    shutil.rmtree(dados, ignore_errors=True)
    dados.mkdir(parents=True)
    os.environ["LOCALAPPDATA"] = str(dados)
    livro = dados / "escola.pdf"
    shutil.copy2(a.livro, livro)

    import cv2
    import numpy as np
    from PySide6.QtCore import QCoreApplication
    from PySide6.QtWidgets import QApplication

    from core import pipeline as P
    from core.filtros import MAGICO_PRO
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])

    def esperar(condicao, limite=900.0) -> bool:
        fim = time.monotonic() + limite
        while time.monotonic() < fim:
            QCoreApplication.processEvents()
            if condicao():
                return True
            time.sleep(0.01)
        return condicao()

    janela = JanelaPrincipal()
    janela.resize(1280, 760)
    janela.show()
    janela.move(-3000, -3000)
    janela.abrir_livro(str(livro))
    tela = janela.tela_conferir

    def parado() -> bool:
        p = tela.previas
        return (p is not None and not p._pedidas and p._pool.activeThreadCount() == 0
                and tela.tira._pool.activeThreadCount() == 0 and tela.todas._pool.activeThreadCount() == 0)

    def assentar(limite=1200.0) -> bool:
        calma = [0]

        def calmo():
            calma[0] = calma[0] + 1 if parado() else 0
            return calma[0] > 20
        return esperar(calmo, limite)

    esperar(lambda: tela.previas is not None and tela.previas.ja_pronta(0, tela._dpi_atual) is not None)
    for indice in (11, 12):
        tela.ir_para_pagina(indice)
        tela._escolher_filtro(MAGICO_PRO)
        assentar()
    tela.paineis.automatico.botao_escolher.click()
    aberta = tela.pilha_da_tela.currentWidget() is tela.todas
    terminou = assentar()

    def numpy(pix):
        from PySide6.QtGui import QImage
        img = pix.toImage().convertToFormat(QImage.Format_RGB888)
        d = np.frombuffer(img.constBits(), np.uint8).reshape(img.height(), img.bytesPerLine())
        return cv2.cvtColor(d[:, :3 * img.width()].reshape(img.height(), img.width(), 3), cv2.COLOR_RGB2BGR)

    figurinhas = {}
    for quadro in tela.todas.quadros:
        for n, item in enumerate(quadro.itens):
            if 9 <= item.indice <= 14:
                pix = quadro.pixmaps[n]
                if pix is not None and not pix.isNull():
                    figurinhas[item.indice] = numpy(pix)
                    cv2.imwrite(str(saida / f"figurinha-p{item.indice + 1:02d}.png"), figurinhas[item.indice])
    tela.todas.grab().save(str(saida / "todas-as-paginas.png"))

    # o PDF de verdade das páginas 12 e 13 (as outras tiradas do livro só na cópia)
    copia = copy.deepcopy(tela.projeto)
    for i, p in enumerate(copia.paginas):
        p.apagada = i not in (11, 12)
    entregues = []
    escrever = P._escrever
    P._escrever = lambda e, img, mono, proj: (entregues.append(img.copy()), escrever(e, img, mono, proj))[1]
    copia.caminho_saida = str(dados / "prova.pdf")
    try:
        P.processar(copia)
    finally:
        P._escrever = escrever
    medidas = {"codigo": str(codigo), "grade_abriu": aberta, "terminou": terminou}
    for indice, do_pdf in zip((11, 12), entregues):
        cv2.imwrite(str(saida / f"pdf-p{indice + 1:02d}.png"), do_pdf)
        fig = figurinhas.get(indice)
        if fig is not None:
            reduzida = cv2.resize(do_pdf, (fig.shape[1], fig.shape[0]), interpolation=cv2.INTER_AREA)
            reduzida = reduzida if reduzida.ndim == 3 else cv2.cvtColor(reduzida, cv2.COLOR_GRAY2BGR)
            cv2.imwrite(str(saida / f"pdf-p{indice + 1:02d}-diminuida.png"), reduzida)
            medidas[f"pagina {indice + 1}"] = round(float(np.abs(fig.astype(int) - reduzida.astype(int)).mean()), 2)
        else:
            medidas[f"pagina {indice + 1}"] = "a figurinha ficou cinza"
    (saida / "medidas.json").write_text(json.dumps(medidas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(medidas, ensure_ascii=False))
    if janela.previas is not None:
        janela.previas.parar()
    janela.close()
    app.processEvents()


if __name__ == "__main__":
    main()
