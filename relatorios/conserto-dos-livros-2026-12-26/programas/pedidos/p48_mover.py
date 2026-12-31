# Página de outro tamanho, com a ferramenta Mover, como o Kaique (conserto dos livros, 31/12/2026): "tamanho da folha..." com o
# tamanho das outras, "Tamanho do conteúdo" em %, e arrastar a página até o lugar. GUARDA["mover48"] = {página: {"folha": [cm, cm],
# "escala": %, "anda": [mm para a direita, mm para baixo]}}. Sem "folha" (só empurrar o texto; dar "alt_mm", a altura da página), o tamanho não muda. Só com a janela "tamanho da folha" aberta pelo próprio botão.
from PySide6.QtCore import QPoint, QTimer
from PySide6.QtWidgets import QWidget, QPushButton
from PySide6.QtTest import QTest
from ui.tela_conferir import ABA_MOVER
from core import unidades
c = J.tela_conferir
for n, a in GUARDA["mover48"].items():
    n = int(n)
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1, lambda: False)
    if c.aba_atual != ABA_MOVER:
        QTest.keyClick(c, Qt.Key_F); esperar(5, lambda: c.aba_atual == ABA_MOVER)
    escreva("ferramenta:", c.aba_atual); esperar(4, lambda: False)
    pg = J.projeto.paginas[n - 1]
    def preencher():
        d = modal()
        if type(d).__name__ != "DialogoTamanhoDaFolha":
            QTimer.singleShot(300, preencher); return
        d.campo_largura.setValue(unidades.de_cm(a["folha"][0], d.unidade)); d.campo_altura.setValue(unidades.de_cm(a["folha"][1], d.unidade))
        [b for b in d.findChildren(QPushButton) if b.text() == "OK"][0].click()
    if a.get("folha"):
        QTimer.singleShot(300, preencher)
        [b for b in c.findChildren(QPushButton) if b.isVisible() and b.text() == "tamanho da folha..."][0].click()
        esperar(3, lambda: False)
    if a.get("escala"):
        c.campo_tamanho_do_conteudo.setValue(int(a["escala"])); esperar(4, lambda: False)
    vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
    dx, dy = a["anda"]
    if dx or dy:
        # pontos da tela por mm: pela área branca que o visualizador mostra
        r = vis._area                 # a área branca na tela (só leio)
        k = r.height() / (a["folha"][1] * 10 if a.get("folha") else a["alt_mm"])
        escreva("área na tela:", r, "k:", k)
        if k:
            m = vis.rect().center()
            f = QPoint(int(m.x() + dx * k), int(m.y() + dy * k))
            QTest.mouseMove(vis, m); esperar(.2); QTest.mousePress(vis, Qt.LeftButton, Qt.NoModifier, m); esperar(.2)
            for i in range(1, 11):
                QTest.mouseMove(vis, QPoint(m.x() + (f.x() - m.x()) * i // 10, m.y() + (f.y() - m.y()) * i // 10)); esperar(.05)
            QTest.mouseRelease(vis, Qt.LeftButton, Qt.NoModifier, f); esperar(3, lambda: False)
    foto(J, RASCUNHO / f"conf/mover-p{n:03d}.png")
    escreva(n, "folha", pg.tamanho_folha_cm, "escala", pg.conteudo_escala, "lugar", pg.conteudo_deslocamento, "à mão", pg.mexida_a_mao)
QTest.keyClick(c, Qt.Key_X); esperar(2)
