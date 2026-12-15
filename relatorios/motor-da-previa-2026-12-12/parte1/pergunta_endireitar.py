"""A foto da pergunta sobre o Endireitar (D-634): o que aparece enquanto a pessoa gira a pagina pela bolinha azul.

Abre a copia do Palatino 9 do gabarito no programa, escondido; roda o Automatico com as etapas do campo "caminho" dela e
poe o filtro e as opcoes do mesmo campo; abre a ferramenta Endireitar; pega a bolinha com o mouse e gira 8 graus SEM
soltar; guarda a peca da tela antes e no meio do giro, e a folha como veio do livro. Monta a imagem em faixas.
Uso (da raiz da copia): python relatorios/motor-da-previa-2026-12-12/parte1/pergunta_endireitar.py
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
TMP = RAIZ / "_tmp" / f"endireitar-{os.getpid()}"         # uma pasta nova por vez: o livro abre do zero
NOME = "palatino_p009"


def fotos() -> dict:
    (TMP / "projetos").mkdir(parents=True, exist_ok=True)
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    os.environ["LOCALAPPDATA"] = str(TMP / "dados")
    from PySide6.QtCore import QPoint, Qt
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QApplication

    import projetos
    projetos.pasta_dos_projetos = lambda: TMP / "projetos"
    from core.filtros import PRETO_E_BRANCO
    from core.pdf_io import abrir_pdf, pagina_para_array
    from tests import test_decisoes_motor_da_previa as T
    from tests.ajudante_do_automatico import rodar_como_o_conferir
    from tests.test_motor_da_previa_na_tela import _numpy
    from ui.janela_principal import JanelaPrincipal
    from ui.tela_conferir import ABA_ANGULO

    _app = QApplication.instance() or QApplication([])
    dados = json.loads((RAIZ / "gabarito" / "lista.json").read_text(encoding="utf-8"))["paginas"][NOME]
    c = dados["caminho"]
    assert c["filtro"] == "Preto e branco" and c["opcoes"] == ["Só as letras", "Guardar tudo"], c
    livro = TMP / "livro.pdf"
    livro.write_bytes((RAIZ / "gabarito" / dados["pdf"]).read_bytes())
    janela = JanelaPrincipal()
    janela.resize(1500, 1000)
    janela.abrir_livro(str(livro))
    T._esperar(lambda: janela.projeto is not None and janela.previas is not None, "o livro abrir", 120)
    if getattr(janela, "aviso_do_fundo", None) is not None:
        janela.aviso_do_fundo.done(0)
    assert rodar_como_o_conferir(janela, detectar_regioes=True)      # endireitar, cortar, limpar e gravuras
    tela = janela.tela_conferir
    janela.show()
    tela.escolher_ferramenta("zoom")
    T._escolher_o_filtro(tela, PRETO_E_BRANCO)
    T._assentar(tela)
    tela.escolhas_misto.caixa.click()
    tela.escolhas_misto.botoes["tudo"].click()
    T._assentar(tela)
    tela.escolher_ferramenta("endireitar")
    T._assentar(tela)
    vis = tela.visualizadores[ABA_ANGULO]
    antes = _numpy(vis.grab())
    area = vis._area
    pega = next(QPoint(x, y) for y in range(area.top() - 30, area.bottom() + 30, 3)
                for x in range(area.left() - 30, area.right() + 30, 3) if vis._sobre_a_alca(QPoint(x, y)))
    centro, a = area.center(), math.radians(8)
    dx, dy = pega.x() - centro.x(), pega.y() - centro.y()
    alvo = QPoint(round(centro.x() + dx * math.cos(a) - dy * math.sin(a)),
                  round(centro.y() + dx * math.sin(a) + dy * math.cos(a)))
    QTest.mousePress(vis, Qt.LeftButton, Qt.NoModifier, pega)
    QTest.mouseMove(vis, QPoint((pega.x() + alvo.x()) // 2, (pega.y() + alvo.y()) // 2))
    QTest.mouseMove(vis, alvo)
    for _ in range(5):
        QApplication.processEvents()
    print("giro ao vivo:", vis.giro_ao_vivo(), "recorte:", tela.projeto.paginas[0].recorte)
    girando = _numpy(vis.grab())
    doc = abrir_pdf(str(livro))
    folha = pagina_para_array(doc, 0, dpi=100)
    doc.close()
    tela.previas.parar()
    janela.close()
    return {"antes": antes, "girando": girando, "folha": folha}


def montar(f: dict) -> None:
    """As duas colunas no mesmo tamanho de letra: a folha do livro (azul) e a tela no meio do giro (laranja)."""
    import cv2
    from PIL import Image, ImageDraw, ImageFont

    fonte = lambda n, forte=False: ImageFont.truetype(f"C:/Windows/Fonts/segoeui{'b' if forte else ''}.ttf", n)
    altura, topo, faixa = 1000, 130, 130
    girando = f["girando"][:, 230:880]
    colunas = [
        ("A FOLHA DO LIVRO, como veio", "Circulado: o papel embaixo da moldura", f["folha"], (40, 90, 170),
         [(0.02, 0.868, 0.98, 0.995)]),
        ("HOJE, no meio do giro (8 graus)", "Circulado: aqui ele devia aparecer; só gira a página já cortada", girando,
         (205, 105, 20), [(0.04, 0.925, 0.56, 0.997)]),
    ]
    prontas = []
    for titulo, frase, img, cor, voltas in colunas:
        largura = round(img.shape[1] * altura / img.shape[0])
        q = Image.fromarray(cv2.cvtColor(cv2.resize(img, (largura, altura), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB))
        d = ImageDraw.Draw(q)
        for x0, y0, x1, y1 in voltas:
            d.ellipse([x0 * largura, y0 * altura, x1 * largura, y1 * altura], outline=(220, 0, 0), width=6)
        c = Image.new("RGB", (max(largura, 720), altura + faixa), "white")
        d = ImageDraw.Draw(c)
        d.rectangle([0, 0, c.width, 60], fill=cor)
        d.text((14, 10), titulo, font=fonte(30, True), fill="white")
        d.text((14, 74), frase, font=fonte(22), fill=(190, 0, 0))
        c.paste(q, ((c.width - largura) // 2, faixa))
        prontas.append(c)
    tudo = Image.new("RGB", (sum(c.width for c in prontas) + 60, altura + faixa + topo + 20), "white")
    d = ImageDraw.Draw(tudo)
    d.text((20, 12), "Ferramenta Endireitar: o que aparece enquanto a pessoa gira", font=fonte(38, True), fill="black")
    d.text((20, 72), "Palatino, página 9: endireitada, cortada, Preto e branco + Só as letras + Guardar tudo. "
           "Bolinha azul segurada, sem soltar.", font=fonte(23), fill=(60, 60, 60))
    x = 20
    for c in prontas:
        tudo.paste(c, (x, topo))
        x += c.width + 20
    tudo.save(AQUI / "pergunta-endireitar.png")


def main() -> None:
    import cv2
    f = fotos()
    for nome, img in f.items():
        cv2.imencode(".png", img)[1].tofile(str(TMP / f"{nome}.png"))
    montar(f)


if __name__ == "__main__":
    main()
