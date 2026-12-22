"""A imagem da pergunta ao Samuel (D-1032): o Siebmacher 9 e o Marial 7 não têm filtro escolhido no caminho delas, e a
prova desta ordem precisa delas. A imagem mostra cada uma nos quatro filtros, como sai no PDF, depois das etapas da
proposta aceita em 11/12 (relatorios/construcao-2026-12-01/caminho-das-paginas-2026-12-11/proposta.md: Siebmacher 9 com
Endireitar, Cortar, Limpar, Gravuras e fotos e Margens iguais; Marial 7 com Endireitar, Cortar e Limpar).

O programa de verdade, escondido (QT_QPA_PLATFORM=offscreen), com pasta de dados própria; cada página num livro só dela
(cópia da página-gabarito). O Automático roda com as etapas (e o Preto e branco, só para rodar); depois, na área de
trabalho, cada filtro é escolhido no painel e o PDF gerado (e o filtro volta com o desfazer).

Uso: python pergunta_filtro.py <pasta com os PDFs de uma página> <imagem de saída .png>
"""

from __future__ import annotations

import copy
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

import cv2  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

PAGINAS = {
    "siebmacher_p009": ("Siebmacher (Schön Neues Modell Buch), página 9",
                        ["endireitar", "cortar", "limpar", "gravuras", "margens"]),
    "marial_p007": ("Marial, página 7", ["endireitar", "cortar", "limpar"]),
}
FILTROS = ["original", "preto_e_branco", "melhorar", "magico_pro"]


def _fonte(t):
    for nome in ("arial.ttf", "segoeui.ttf"):
        try:
            return ImageFont.truetype(nome, t)
        except OSError:
            continue
    return ImageFont.load_default()


def main() -> None:
    from pasta_de_dados_dos_scripts import isolar_pasta_de_dados

    dados = isolar_pasta_de_dados("pergunta_filtro")
    import projetos
    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication

    import core.pipeline as P
    from core import automatico as A
    from core.filtros import NOMES_AMIGAVEIS
    from ui.automatico import _guardiao
    from ui.janela_principal import JanelaPrincipal

    app = QApplication.instance() or QApplication([])
    (dados / "projetos").mkdir(exist_ok=True)
    projetos.pasta_dos_projetos = lambda: dados / "projetos"

    def esperar(condicao, segundos=600.0):
        fim, n = time.monotonic() + segundos, 0
        while time.monotonic() < fim:
            app.processEvents()
            n = n + 1 if condicao() else 0
            if n > 8:
                return
            time.sleep(0.01)
        raise SystemExit("não chegou a tempo")

    def pdf_do(projeto, nome):
        entregues = []
        escrever = P._escrever
        P._escrever = lambda e, img, mono, p: (entregues.append(img.copy()), escrever(e, img, mono, p))[1]
        try:
            c = copy.deepcopy(projeto)
            c.montar_cadernos = False
            c.caminho_saida = str(dados / f"{nome}.pdf")
            P.processar(c)
        finally:
            P._escrever = escrever
        return entregues[0]

    linhas = []
    for nome, (rotulo, etapas) in PAGINAS.items():
        janela = JanelaPrincipal()
        janela.resize(1400, 860)
        livro = dados / f"{nome}.pdf"
        livro.write_bytes((Path(sys.argv[1]) / f"{nome}.pdf").read_bytes())
        janela.abrir_livro(str(livro))
        tela = janela.tela_conferir
        if getattr(janela, "aviso_do_fundo", None) is not None:
            janela.aviso_do_fundo.done(0)
        grande = janela.abrir_o_automatico()
        painel = grande.antes_e_depois
        esperar(lambda: not painel.calculando())
        for etapa in A.ETAPAS:
            item = grande.lista.item_da_etapa(etapa)
            querida = Qt.Checked if etapa in etapas else Qt.Unchecked
            if item.checkState() != querida:
                item.setCheckState(querida)
        grande.radios_de_filtro["preto_e_branco"].click()
        esperar(lambda: not painel.calculando())
        janela._fechar_a_janela_do_automatico()
        for tarefa in list(_guardiao().tarefas):
            tarefa.wait(600000)
        assert janela.rodar_o_automatico(esperar=True, perguntar=False)

        def parado():
            pv = tela.previas
            return not pv._pedidas and pv._pool.activeThreadCount() == 0
        esperar(parado)
        imagens = []
        for f in FILTROS:
            mudou = janela.projeto.paginas[0].filtro != f
            if mudou:
                tela.paineis.filtro_da_pagina.filtro_escolhido.emit(f)
                esperar(parado)
            imagens.append((NOMES_AMIGAVEIS[f], pdf_do(janela.projeto, f"{nome}-{f}")))
            if mudou:
                tela.desfazer()
                esperar(parado)
        nomes_das_etapas = ", ".join(A.NOMES[e] for e in etapas)
        linhas.append((rotulo, nomes_das_etapas, imagens))
        tela.previas.parar()
        janela.close()

    altura = 640
    blocos = []
    for rotulo, etapas, imagens in linhas:
        reduzidas = []
        for nome, img in imagens:
            img = img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
            e = altura / img.shape[0]
            reduzidas.append((nome, cv2.resize(img, (int(img.shape[1] * e), altura), interpolation=cv2.INTER_AREA)))
        blocos.append((rotulo, etapas, reduzidas))
    largura = max(sum(r.shape[1] + 30 for _, r in b[2]) for b in blocos) + 60
    tela_toda = Image.new("RGB", (max(largura, 1500), 120 + len(blocos) * (altura + 130)), "white")
    d = ImageDraw.Draw(tela_toda)
    d.text((30, 15), "As duas páginas de teste sem filtro escolhido: como cada uma sai no PDF em cada filtro",
           fill=(20, 20, 20), font=_fonte(32))
    d.text((30, 65), "Livro aberto do zero; o Automático com as etapas de cada uma (abaixo); depois, o filtro escolhido "
           "no painel \"Filtro da página\".", fill=(60, 60, 60), font=_fonte(20))
    y = 120
    for rotulo, etapas, reduzidas in blocos:
        d.text((30, y), rotulo, fill=(0, 70, 160), font=_fonte(28))
        d.text((30, y + 38), f"etapas: {etapas}", fill=(60, 60, 60), font=_fonte(20))
        x = 30
        for nome, r in reduzidas:
            d.text((x, y + 70), nome, fill=(20, 20, 20), font=_fonte(24))
            tela_toda.paste(Image.fromarray(cv2.cvtColor(r, cv2.COLOR_BGR2RGB)), (x, y + 105))
            x += r.shape[1] + 30
        y += altura + 130
    tela_toda.save(sys.argv[2])


if __name__ == "__main__":
    main()
