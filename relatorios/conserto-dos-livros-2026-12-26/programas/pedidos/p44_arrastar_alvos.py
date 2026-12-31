# Corte à mão, justo nos quatro lados (D-1151, "faz em um tirar a mão"): para cada página de rascunho/justo/alvos.json
# (calculado por calc_justo.py), na ferramenta Cortar (tecla X), arrasta com o mouse do Qt as QUATRO alças do retângulo
# verde (o quadradinho do meio de cada lado) até o retângulo do texto, sem o fio da lombada. Quem corta é o programa;
# o alvo só diz para onde arrastar. Confere cada página pelo recorte que o programa gravou; foto depois de cada uma.
import json
from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QWidget
from PySide6.QtTest import QTest

c = J.tela_conferir
alvos = json.loads((RASCUNHO / "justo/alvos.json").read_text(encoding="utf-8"))


def arrastar(w, de, para):
    QTest.mouseMove(w, QPoint(*de)); esperar(0.2)
    QTest.mousePress(w, Qt.LeftButton, Qt.NoModifier, QPoint(*de)); esperar(0.2)
    for k in range(1, 11):
        QTest.mouseMove(w, QPoint(de[0] + (para[0] - de[0]) * k // 10, de[1] + (para[1] - de[1]) * k // 10)); esperar(0.04)
    QTest.mouseRelease(w, Qt.LeftButton, Qt.NoModifier, QPoint(*para)); esperar(0.8, lambda: False)


def retangulo(f, rec):
    x0, y0, x1, y1 = f
    rx, ry, rw, rh = rec if rec else (0, 0, 1, 1)
    return (round(x0 + rx * (x1 - x0)), round(y0 + ry * (y1 - y0)),
            round(x0 + (rx + rw) * (x1 - x0)), round(y0 + (ry + rh) * (y1 - y0)))


QTest.keyClick(c, Qt.Key_X); esperar(3)
so = GUARDA.get("so_estas")
for chave, a in alvos.items():
    n = int(chave)
    if so and n not in so:
        continue
    if "alvo" not in a or a["nota"] < 0.5 or a.get("fio_dentro_do_alvo"):
        escreva(f"p. {n}: NÃO arrastei ({a})"); continue
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(3, lambda: False)
    vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
    tx0, ty0, tx1, ty1 = a["alvo"]
    # duas voltas: às vezes o programa ainda está ocupado e uma alça não pega (31/12: 3 de 84); a segunda só mexe no que faltou
    for lado in ("esquerda", "direita", "cima", "baixo") * 2:
        x0, y0, x1, y1 = retangulo(a["folha"], J.projeto.paginas[n - 1].recorte)
        xm, ym = (x0 + x1) // 2, (y0 + y1) // 2
        de, para = {"esquerda": ((x0, ym), (tx0, ym)), "direita": ((x1, ym), (tx1, ym)),
                    "cima": ((xm, y0), (xm, ty0)), "baixo": ((xm, y1), (xm, ty1))}[lado]
        if abs(de[0] - para[0]) + abs(de[1] - para[1]) == 0:   # era <= 1; 31/12: um ponto a mais no corte fez o livro todo crescer
            continue
        arrastar(vis, de, para)
    final = retangulo(a["folha"], J.projeto.paginas[n - 1].recorte)
    ok = all(abs(u - v) <= 1 for u, v in zip(final, a["alvo"]))
    foto(vis, RASCUNHO / f"justo/depois-p{n:03d}.png")
    escreva(f"p. {n}: alvo {a['alvo']} corte {final} {'CONFERE' if ok else 'NÃO CONFERE'} recorte {J.projeto.paginas[n - 1].recorte}")
