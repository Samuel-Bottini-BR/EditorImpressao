"""Investigacao da previa (D-1041, 12/12/2026): a PAGINA GRANDE da tela contra o PDF gerado.

O que faz: com copias dos livros e pasta de dados separada, abre a janela do programa fora da tela,
vai a uma pagina, escolhe um filtro pelo mesmo metodo do clique no cartao, espera a tela assentar
(nada na fila das previas) e guarda a imagem da pagina grande. Depois gera o PDF so daquela pagina
com core.pipeline.processar, numa copia do projeto, e compara as duas reduzidas ao mesmo tamanho.
Grava os PNG e um resumo em `prints/grande/`. So le os livros; nao muda nada do programa.
Uso: .venv\\Scripts\\python.exe previa_contra_pdf.py <rascunho>
"""
from __future__ import annotations

import copy
import os
import shutil
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
PRINTS = Path(__file__).resolve().parent / "prints" / "grande"
ACERVO = Path(r"D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA TESTE")
# livro (comeco do nome), nome curto, paginas de 1 em diante
CASOS = [("Na escola", "escola", (5, 41)), ("Giovambattista", "palatino", (66, 67)),
         ("Schön", "siebmacher", (9, 11)), ("Marial", "marial", (7,))]


def main() -> None:
    rasc = Path(sys.argv[1])
    (rasc / "projetos").mkdir(parents=True, exist_ok=True)
    PRINTS.mkdir(parents=True, exist_ok=True)
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    os.environ["LOCALAPPDATA"] = str(rasc / "dados")
    import projetos
    projetos.pasta_dos_projetos = lambda: rasc / "projetos"
    import cv2
    import numpy as np
    from PySide6.QtWidgets import QApplication
    from core import etapas, filtros
    from core.pdf_io import abrir_pdf, pagina_para_array
    from core.pipeline import processar
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])

    def esperar(cond, seg=240.0):
        fim = time.monotonic() + seg
        while time.monotonic() < fim:
            app.processEvents()
            if cond():
                return True
            time.sleep(0.03)
        return False

    def gravar(nome, img):
        cv2.imencode(".png", img)[1].tofile(str(PRINTS / f"{nome}.png"))

    print("livro;pagina;filtro;filtro que vale;trocada pela do PDF;tela;pdf;diferenca %;tinta tela %;tinta pdf %", flush=True)
    for comeco, curto, paginas in CASOS:
        origem = next(p for p in ACERVO.glob("*.pdf") if p.name.startswith(comeco))
        livro = rasc / f"{curto}.pdf"
        if not livro.exists():
            shutil.copyfile(origem, livro)
        janela = JanelaPrincipal()
        janela.resize(1400, 860)
        janela.abrir_livro(str(livro))
        for _ in range(20):
            app.processEvents()
        if getattr(janela, "aviso_do_fundo", None) is not None:
            janela.aviso_do_fundo.done(0)
        tela = janela.tela_conferir
        if not esperar(lambda: tela.projeto is not None and tela.previas is not None):
            print(curto, "NAO ABRIU", flush=True)
            continue
        for n in paginas:
            i = n - 1
            tela.ir_para_pagina(i)
            for filtro in (filtros.PRETO_E_BRANCO, filtros.MELHORAR, filtros.MAGICO_PRO):
                tela._escolher_filtro(filtro)
                pv = tela.previas

                def parada():
                    return (pv.ja_pronta(i, tela._dpi_atual) is not None and not pv._pedidas
                            and not pv._medidas_a_espera and pv._pool.activeThreadCount() == 0)
                calma = 0
                fim = time.monotonic() + 240
                while calma < 60 and time.monotonic() < fim:     # uns 2 s seguidos sem nada na fila
                    app.processEvents()
                    calma = calma + 1 if parada() else 0
                    time.sleep(0.03)
                vista = pv.ja_pronta(i, tela._dpi_atual)
                trocada = pv.chave(i, tela._dpi_atual) in pv._iguais_ao_pdf
                cop = copy.deepcopy(tela.projeto)
                for p in cop.paginas:
                    p.apagada = p.indice != cop.paginas[i].indice
                cop.montar_cadernos = False
                saida = rasc / f"{curto}-{n}-{filtro}.pdf"
                cop.caminho_saida = str(saida)
                feito = processar(cop)
                doc = abrir_pdf(feito)
                assert len(doc) == 1, len(doc)
                pdf = pagina_para_array(doc, 0, dpi=300)
                doc.close()
                h, w = vista.shape[:2]
                cor = lambda a: a if a.ndim == 3 else cv2.cvtColor(a, cv2.COLOR_GRAY2BGR)
                pdf_r = cv2.resize(cor(pdf), (w, h), interpolation=cv2.INTER_AREA)
                v = cor(vista)
                a = cv2.GaussianBlur(cv2.cvtColor(v, cv2.COLOR_BGR2GRAY), (3, 3), 0).astype(int)
                b = cv2.GaussianBlur(cv2.cvtColor(pdf_r, cv2.COLOR_BGR2GRAY), (3, 3), 0).astype(int)
                dif = 100 * float((np.abs(a - b) > 48).mean())
                print(f"{curto};{n};{filtro};{etapas.filtro_que_vale(tela.projeto, tela.projeto.paginas[i])};{trocada};"
                      f"{w}x{h};{pdf.shape[1]}x{pdf.shape[0]};{dif:.2f};{100*(a<128).mean():.2f};{100*(b<128).mean():.2f}", flush=True)
                nome = f"{curto}-p{n}-{filtro}".replace(" ", "_")
                gravar(nome + "-tela", v)
                gravar(nome + "-pdf", cor(pdf))
        janela.previas.parar() if janela.previas is not None else None
        janela.close()
        for _ in range(10):
            app.processEvents()
    print("feito", flush=True)


if __name__ == "__main__":
    main()
