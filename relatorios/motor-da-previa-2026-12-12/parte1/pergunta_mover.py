"""A imagem da pergunta sobre o teste antigo do Mover (tests/test_decisoes_mover.py::
test_kaique_folha_do_tamanho_do_corte_arrastar_chega_ao_pdf): os mesmos passos dele, com o desenho da pagina atrasado 1,5 s
de proposito, como numa maquina lenta. Fotografa a ferramenta Mover logo depois do arrasto (a pagina nova ainda vem), depois
de a pagina chegar, e a pagina do PDF. Grava pergunta-mover.png aqui ao lado. O programa roda escondido.

Uso (da raiz da copia): python relatorios/motor-da-previa-2026-12-12/parte1/pergunta_mover.py
"""
from __future__ import annotations

import os
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
TMP = RAIZ / "_tmp" / "pergunta-mover"


def main() -> None:
    guardados = TMP / f"{time.time_ns()}"
    guardados.mkdir(parents=True)
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    os.environ["LOCALAPPDATA"] = str(guardados / "dados")
    import cv2
    import numpy as np
    import projetos
    projetos.pasta_dos_projetos = lambda: guardados
    from PIL import Image, ImageDraw, ImageFont
    from PySide6.QtCore import QPoint
    from PySide6.QtGui import QImage
    from PySide6.QtWidgets import QApplication

    import ui.tarefas as T
    from tests import test_decisoes_mover as M
    from ui.janela_principal import JanelaPrincipal

    _app = QApplication.instance() or QApplication([])
    janela = JanelaPrincipal()
    janela.resize(1280, 657)
    tela, vis = M._no_mover(janela, guardados)
    M._esperar(lambda: not tela.previas._pedidas)
    fazer = T.renderizar_pagina
    T.renderizar_pagina = lambda *a, **k: (time.sleep(1.5), fazer(*a, **k))[1]
    tela.escolher_ferramenta("cortar")
    tela._mover_recorte((0.04, 0.04, 0.92, 0.92))
    tela._mudar_tamanho_da_folha((round(M.LARGURA * 0.92 / M.DPI * 2.54, 2), round(M.ALTURA * 0.92 / M.DPI * 2.54, 2)))
    tela.escolher_ferramenta("mover")
    vis.grab()
    centro = vis._area.center()
    M._arrastar(vis, centro, QPoint(centro.x() - int(vis._area.width() * 0.10), centro.y()))

    def foto():
        """A folha como a ferramenta Mover a pinta, sem o cinza em volta, e o lugar do texto nela."""
        img = vis.grab().toImage().convertToFormat(QImage.Format_RGB888)
        a = np.frombuffer(img.constBits(), np.uint8).reshape(img.height(), img.bytesPerLine())[:, :3 * img.width()]
        a = a.reshape(img.height(), img.width(), 3)
        r, razao = vis._area, img.width() / vis.width()
        x0, y0, x1, y1 = (round(v * razao) for v in (r.left(), r.top(), r.right() + 1, r.bottom() + 1))
        return a[y0:y1, x0:x1].copy(), M._impresso_na_tela(vis)

    assert tela.previas.ja_pronta(0, tela._dpi_atual) is None, "a pagina nova ja tinha chegado"
    na_hora = foto()
    M._esperar(lambda: tela.previas.ja_pronta(0, tela._dpi_atual) is not None)
    M._assentar(30)
    depois = foto()
    pdf = M._gerar(janela, guardados, "depois")[0]
    do_pdf = (pdf, M._caixa_da_tinta(pdf))
    janela.previas.parar()
    janela.close()
    for nome, (_img, caixa) in (("na hora", na_hora), ("depois", depois), ("pdf", do_pdf)):
        print(nome, tuple(round(float(v), 3) for v in caixa))

    letra = lambda t, forte=False: ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if forte else "segoeui.ttf"), t)
    alto, coluna = 620, 480
    quadro = Image.new("RGB", (3 * coluna + 40, alto + 290), "white")
    p = ImageDraw.Draw(quadro)
    p.text((20, 10), "A ferramenta Mover, logo depois de cortar e arrastar", font=letra(34, True), fill="black")
    p.text((20, 58), "Página feita para o teste: cortada, posta numa folha do tamanho do corte e arrastada para a esquerda.",
           font=letra(21), fill=(60, 60, 60))
    for n, (cor, titulo, frase, (img, caixa)) in enumerate((
            ((31, 78, 160), "1. NA HORA", "a página cortada ainda vem:\\naparece a de antes do corte".replace("\\n", chr(10)), na_hora),
            ((24, 120, 60), "2. QUANDO ELA CHEGA", "a página cortada,\\nno lugar do PDF".replace("\\n", chr(10)), depois),
            ((90, 90, 90), "3. O PDF", "a página que sai", do_pdf))):
        x = 20 + n * coluna
        p.rectangle((x, 100, x + coluna - 14, 150), fill=cor)
        p.text((x + 12, 106), titulo, font=letra(27, True), fill="white")
        p.multiline_text((x, 158), frase, font=letra(22), fill="black")
        largo = round(img.shape[1] * alto / img.shape[0])
        folha = Image.fromarray(cv2.resize(img, (largo, alto), interpolation=cv2.INTER_AREA))
        oy = 230
        quadro.paste(folha, (x, oy))
        p.rectangle((x, oy, x + largo, oy + alto), outline=(120, 120, 120))
        beirada = x + caixa[0] * largo
        p.line((beirada, oy, beirada, oy + alto), fill=(220, 0, 0), width=3)
        p.text((x, oy + alto + 8), f"o texto começa a {100 * caixa[0]:.0f}% da folha".replace(".", ","), font=letra(22, True), fill=(200, 0, 0))
    quadro.save(AQUI / "pergunta-mover.png", optimize=True)


if __name__ == "__main__":
    main()
