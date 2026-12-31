# Sombra tirada com "pintar por cima" (branco), sem mexer no corte: para a página da lista que MANDA no tamanho do livro (se ela
# levar corte à mão, todas as outras páginas mudam de tamanho; Análise dialéctica, 31/12/2026). Como o Kaique: ferramenta de marcar
# retângulo, "pintar por cima" no painel, arrastar o retângulo. GUARDA["pintar50"] = {página: [[x0, y0, x1, y1] em fração da
# página mostrada]}; lista vazia = só a foto. Se o programa avisar que o retângulo cobre letras, responde "Voltar" e nada é pintado,
# menos nas páginas de GUARDA["conferi50"]: as que eu já olhei na foto grande e em que o retângulo não encosta em letra nenhuma (o
# programa conta como letra o pontilhado da sombra).
from PySide6.QtCore import QPoint, QTimer
from PySide6.QtWidgets import QPushButton
from PySide6.QtTest import QTest
from core.selecao import PINTAR
from ui.widgets.editor_selecao import FERRAMENTA_RETANGULO
c = J.tela_conferir
for n, caixas in GUARDA["pintar50"].items():
    n = int(n)
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1, lambda: False)
    QTest.keyClick(c, Qt.Key_R); esperar(5, lambda: c.editor_selecao.isVisible()); esperar(3, lambda: False)
    ed = c.editor_selecao
    escreva(f"p. {n}: ferramenta", ed.ferramenta, "tipo", ed.tipo, "visível", ed.isVisible(), "áreas", len(ed.selecao.regioes))
    if ed.ferramenta != FERRAMENTA_RETANGULO:
        escreva("NÃO é o retângulo; não pinto"); continue
    if ed.tipo != PINTAR:
        # Defeito do programa (31/12/2026, Artificium): ao abrir outro livro, o painel "Marcar como" fica em "pintar por cima" e a
        # ferramenta volta para "gravura"; clicar no botão já escolhido não faz nada, e o retângulo sai como gravura. Por isso:
        # outro botão antes, e nada se desenha se a ferramenta não ficou em "pintar por cima".
        [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text() == "letra e traço"][0].click(); esperar(1, lambda: False)
        b = [x for x in J.findChildren(QPushButton) if x.isVisible() and x.text() == "pintar por cima"]
        escreva("botões 'pintar por cima':", len(b)); b[0].click(); esperar(2, lambda: ed.tipo == PINTAR)
    if ed.tipo != PINTAR:
        escreva("a ferramenta NÃO está em 'pintar por cima'; não pinto"); continue
    foto(ed, RASCUNHO / f"justo/pintar-p{n:03d}-antes.png")
    a = ed._calcular_area(); escreva("página na tela:", a.getRect(), "cor", ed.cor_de_pintar)
    (RASCUNHO / f"justo/pintar-p{n:03d}.txt").write_text(repr(a.getRect()), encoding="utf-8")
    for x0, y0, x1, y1 in caixas:
        antes = len(ed.selecao.regioes)
        def avisado():
            d = modal()
            if d is None:
                return
            sim = n in GUARDA.get("conferi50", [])
            escreva("AVISO de letras; respondo:", "Pintar assim mesmo" if sim else "Voltar")
            [b for b in d.findChildren(QPushButton) if b.text() == ("Pintar assim mesmo" if sim else "Voltar")][0].click()
        QTimer.singleShot(2500, avisado)
        p, q = (QPoint(int(a.left() + x * a.width()), int(a.top() + y * a.height())) for x, y in ((x0, y0), (x1, y1)))
        QTest.mousePress(ed, Qt.LeftButton, Qt.NoModifier, p); esperar(.2, lambda: False)
        for i in range(1, 11):
            QTest.mouseMove(ed, QPoint(p.x() + (q.x() - p.x()) * i // 10, p.y() + (q.y() - p.y()) * i // 10)); esperar(.05, lambda: False)
        QTest.mouseRelease(ed, Qt.LeftButton, Qt.NoModifier, q); esperar(3, lambda: False)
        r = ed.selecao.regioes[-1] if len(ed.selecao.regioes) > antes else None
        escreva("pintado:" if r is not None and r.tipo == PINTAR else "NÃO PINTOU:", r)
    esperar(3, lambda: False); foto(ed, RASCUNHO / f"justo/pintar-p{n:03d}-depois.png")
