# Acerta à mão o contorno da foto que "Esta página tem foto" achou (continuação 4, Dicionário de pedagogia, 31/12): ferramenta
# "Mover e mudar o tamanho da área" (tecla A), clique no meio da foto e arrasto do quadradinho do lado. O programa acha um retângulo
# reto; numa foto um pouco inclinada, a tira que fica de fora vira manchas pretas no Preto e branco.
# GUARDA["contorno"] = {pagina: {"me": -0.02, ...}}: o quadradinho (t/m/b + e/c/d) e quanto andar, em fração da página cortada
# (para a esquerda e para cima é negativo). Desenha a página depois, a 150 pontos, com a função do PDF. Desfazer: Ctrl+Z.
import fitz
import numpy as np
from PIL import Image
from PySide6.QtCore import QPoint
from PySide6.QtTest import QTest
from core import pipeline as PL
c = J.tela_conferir
doc = fitz.open(J.projeto.caminho_entrada)
for n, puxoes in GUARDA["contorno"].items():
    QTest.keyClick(c, Qt.Key_E); esperar(0.3)
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(1)
    QTest.keyClick(c, Qt.Key_A); esperar(3)
    ed = c.editor_selecao
    if not ed.isVisible() or ed.ferramenta != "ajustar":
        escreva(f"p. {n}: a ferramenta não abriu ({ed.ferramenta})"); continue
    pg = J.projeto.paginas[n - 1]
    i = [k for k, r in enumerate(ed.selecao.regioes) if r.tipo == "gravura"][0]
    escreva(f"p. {n}: antes", [[round(v, 4) for v in q] for q in ed.selecao.regioes[i].pontos], "regioes", len(ed.selecao.regioes))
    meio = ed._caixa_na_tela(ed.selecao.regioes[i]).center()
    QTest.mouseClick(ed, Qt.LeftButton, Qt.NoModifier, meio); esperar(0.5)
    for alca, anda in puxoes.items():
        if ed.escolhida is None:
            escreva("   nada escolhido"); break
        de = ed._alcas(ed._caixa_na_tela(ed.selecao.regioes[ed.escolhida]))[alca].center()
        a = ed._area
        para = de + (QPoint(round(anda * a.width()), 0) if alca[0] == "m" else QPoint(0, round(anda * a.height())))
        QTest.mousePress(ed, Qt.LeftButton, Qt.NoModifier, de); esperar(0.2)
        for k in range(1, 9):
            QTest.mouseMove(ed, de + (para - de) * k / 8); esperar(0.03)
        QTest.mouseRelease(ed, Qt.LeftButton, Qt.NoModifier, para); esperar(1)
    pg = J.projeto.paginas[n - 1]
    escreva("   depois", [[[round(v, 4) for v in q] for q in r["pontos"]] for r in pg.selecao if r["tipo"] == "gravura"], "origem",
            [r["origem"] for r in pg.selecao if r["tipo"] == "gravura"])
    img, _m = PL.renderizar_pagina(doc, J.projeto, pg, dpi=150)
    v = np.asarray(img); v = v[..., ::-1] if v.ndim == 3 else v
    d = CONF / f"contorno-p{n:03d}.png"
    Image.fromarray(v).convert("RGB").save(d); escreva("  ", d)
QTest.keyClick(c, Qt.Key_E)
doc.close()
