# Corte à mão, justo nos quatro lados, nas páginas GUARDA["justo"] (números de página do programa), na ferramenta Cortar
# (tecla X), arrastando com o mouse do Qt (apertar, mover, soltar) as QUATRO alças do retângulo verde, como o Kaique.
# Pedido do Samuel de 24/12 (D-1151): "faz em um tirar a mão para eu ver como fica".
#
# O que é meu (ajuda) e o que é do programa: EU calculo para onde arrastar cada alça, olhando a imagem que a própria
# ferramenta mostra (o retângulo do texto, sem o fio fino da lombada nem pontinhos, com 4 pontos de folga); O PROGRAMA
# faz o corte com os arrastos de verdade na tela dele. Cada página: foto antes e depois, e o recorte que o programa
# gravou. Lição de 23/12: a ferramenta mostra a folha inteira (não o corte automático) e puxar uma alça só deixa o corte
# maior que o das outras páginas; por isso as quatro, justas.
#
# Seguro mudar: a folga. Arriscado: arrastar fora do quadradinho da alça (o retângulo se move em vez de mudar de tamanho:
# aconteceu em 23/12); por isso cada arrasto é conferido pelo recorte gravado, e a página é anotada se não bater.
import cv2
import numpy as np
from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QWidget
from PySide6.QtTest import QTest

c = J.tela_conferir
FOLGA = 4


def imagem(alvo):
    from PySide6.QtGui import QImage
    q = alvo.grab().toImage().convertToFormat(QImage.Format.Format_RGB32)
    w, h = q.width(), q.height()
    arr = np.frombuffer(bytes(q.constBits()), dtype=np.uint8).reshape(h, q.bytesPerLine() // 4, 4)[:, :w, :3]
    return cv2.cvtColor(arr, cv2.COLOR_BGR2GRAY)


def arrastar(alvo, de, para):
    QTest.mouseMove(alvo, QPoint(*de)); esperar(0.2)
    QTest.mousePress(alvo, Qt.LeftButton, Qt.NoModifier, QPoint(*de)); esperar(0.2)
    for k in range(1, 11):
        QTest.mouseMove(alvo, QPoint(de[0] + (para[0] - de[0]) * k // 10, de[1] + (para[1] - de[1]) * k // 10)); esperar(0.04)
    QTest.mouseRelease(alvo, Qt.LeftButton, Qt.NoModifier, QPoint(*para)); esperar(4, lambda: False)


def retangulo(pag, rec):
    """O retângulo do corte na tela, a partir do recorte gravado (x, y, largura, altura, em frações da folha)."""
    x0, y0, x1, y1 = pag
    rx, ry, rw, rh = rec if rec else (0, 0, 1, 1)
    return (round(x0 + rx * (x1 - x0)), round(y0 + ry * (y1 - y0)),
            round(x0 + (rx + rw) * (x1 - x0)), round(y0 + (ry + rh) * (y1 - y0)))


QTest.keyClick(c, Qt.Key_X); esperar(3)
resultado = {}
for n in GUARDA["justo"]:
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(10, lambda: False)
    vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
    alvo = vis.viewport() if hasattr(vis, "viewport") else vis
    pg = J.projeto.paginas[n - 1]
    if pg.recorte:
        escreva(f"p. {n}: já tinha corte à mão {pg.recorte}; parto dele")
    g = imagem(alvo)
    foto(alvo, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-justo-p{n:03d}-antes.png")
    claro = (g > 150).astype(np.uint8)
    ys, xs = np.nonzero(claro)
    pag = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)   # a folha na tela
    px0, py0, px1, py1 = pag
    escuro = (g[py0 + 3:py1 - 3, px0 + 3:px1 - 3] < 110).astype(np.uint8)
    nn, rot, est, _ = cv2.connectedComponentsWithStats(escuro, connectivity=8)
    caixas = []
    for i in range(1, nn):
        x, y, bw, bh, area = est[i]
        if area < 3:
            continue                                   # pontinho
        if bh > 30 and bw <= 8:
            continue                                   # o fio da lombada (comprido e fino)
        W, H = escuro.shape[1], escuro.shape[0]
        if x <= 3 or y <= 3 or x + bw >= W - 3 or y + bh >= H - 3:
            continue                                   # a borda preta do scanner (encosta na beirada da folha)
        if bh > 60 and bw > 25:
            continue                                   # mancha grande (sombra), não é letra
        caixas.append((x, y, x + bw, y + bh))
    # pedaços do fio da lombada partido: estreitos, na mesma coluna (até 4 pontos), muitos, de cima a baixo
    estreitos = [b for b in caixas if b[2] - b[0] <= 6]
    fora = set()
    for b in estreitos:
        cx = (b[0] + b[2]) / 2
        col = [o for o in estreitos if abs((o[0] + o[2]) / 2 - cx) <= 4]
        if len(col) >= 4 and max(o[3] for o in col) - min(o[1] for o in col) > 100:
            fora.update(col)
    caixas = [b for b in caixas if b not in fora]
    if not caixas:
        escreva(f"p. {n}: não achei texto; pulei"); continue
    tx0 = min(b[0] for b in caixas) + px0 + 3 - FOLGA
    ty0 = min(b[1] for b in caixas) + py0 + 3 - FOLGA
    tx1 = max(b[2] for b in caixas) + px0 + 3 + FOLGA
    ty1 = max(b[3] for b in caixas) + py0 + 3 + FOLGA
    tx0, ty0, tx1, ty1 = max(tx0, px0), max(ty0, py0), min(tx1, px1), min(ty1, py1)
    passos = []
    for lado in ("esquerda", "direita", "cima", "baixo"):
        x0, y0, x1, y1 = retangulo(pag, J.projeto.paginas[n - 1].recorte)
        xm, ym = (x0 + x1) // 2, (y0 + y1) // 2
        de, para = {"esquerda": ((x0, ym), (tx0, ym)), "direita": ((x1, ym), (tx1, ym)),
                    "cima": ((xm, y0), (xm, ty0)), "baixo": ((xm, y1), (xm, ty1))}[lado]
        if de == para:
            continue
        arrastar(alvo, de, para)
        passos.append((lado, de, para, J.projeto.paginas[n - 1].recorte))
    final = retangulo(pag, J.projeto.paginas[n - 1].recorte)
    ok = all(abs(a - b) <= 3 for a, b in zip(final, (tx0, ty0, tx1, ty1)))
    foto(alvo, RAIZ / f"saida_edicao3b/piloto/fotos/{GUARDA.get('nome','x')}-justo-p{n:03d}-depois.png")
    resultado[n] = {"folha": pag, "alvo": (tx0, ty0, tx1, ty1), "final": final, "ok": ok,
                    "recorte": J.projeto.paginas[n - 1].recorte}
    escreva(f"p. {n}: folha {pag} texto {(tx0, ty0, tx1, ty1)} corte {final} {'CONFERE' if ok else 'NÃO CONFERE'}")
GUARDA["justo_resultado"] = resultado
