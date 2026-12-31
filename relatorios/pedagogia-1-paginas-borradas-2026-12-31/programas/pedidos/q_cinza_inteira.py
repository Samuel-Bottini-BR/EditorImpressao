# Uma página borrada em tons de cinza com o papel claro (D-1200), pela janela, como o Kaique, nas páginas do programa
# GUARDA["cinza"]: tecla R (o retângulo da ferramenta Marcar) já em "gravura ou foto", arrasta de fora do canto de cima à
# esquerda até fora do canto de baixo à direita (ou GUARDA["ate"][n] = (x0, y0, x1, y1) em frações da página), tecla E
# (a mão) e, no painel "Filtro da página", liga "Gravuras em tons de cinza" e, em "Mais ajustes", "Igualar a luz da
# página". Escreve o que ficou gravado em cada página. Para na primeira que não der (nada fica calado).
# Arriscado: rodar duas vezes na mesma página soma outra área por cima (por isso ele pula a página já feita).
from PySide6.QtTest import QTest
from PySide6.QtCore import QPoint
from ui.tela_conferir import PAINEL_FILTRO
c = J.tela_conferir
def caixinha(cx):
    """Clica na caixinha se estiver desligada; abre a parte recolhida do painel antes, clicando no título."""
    if not cx.isVisible():
        pai = cx.parentWidget()
        while pai is not None and not hasattr(pai, "cabeca"):
            pai = pai.parentWidget()
        assert pai is not None, "não achei o título da parte recolhida"
        QTest.mouseClick(pai.cabeca, Qt.LeftButton); esperar(0.6)
    assert cx.isVisible() and cx.isEnabled(), f"caixinha fora da vista: {cx.text()}"
    if not cx.isChecked():
        cx.click(); esperar(1.2)
for n in GUARDA["cinza"]:
    QTest.keyClick(c, Qt.Key_E); esperar(0.3)
    c.ir_para_pagina(n - 1); esperar(10, lambda: c.indice_pagina == n - 1); esperar(0.6)
    pg = J.projeto.paginas[n - 1]
    assert c.indice_pagina == n - 1 and pg.filtro == "preto_e_branco", (n, c.indice_pagina, pg.filtro)
    if pg.gravuras_em_tons_de_cinza and pg.luz_igualar:
        escreva(f"p. {n}: já estava feita"); continue
    antes = len(pg.selecao or [])
    QTest.keyClick(c, Qt.Key_R)
    ed = c.editor_selecao
    esperar(20, lambda: ed.isVisible() and ed.isEnabled()); esperar(2.5)
    x0, y0, x1, y1 = GUARDA.get("ate", {}).get(n, (-0.03, -0.03, 1.03, 1.03))
    r = ed._calcular_area()
    def ponto(fx, fy):
        # começa sempre dentro do quadro; soltar fora dele vale (o Qt segura o mouse durante o arrasto)
        return QPoint(max(int(r.x() + fx * r.width()), 0), max(int(r.y() + fy * r.height()), 0))
    a, b = ponto(x0, y0), ponto(x1, y1)
    QTest.mousePress(ed, Qt.LeftButton, Qt.NoModifier, a)
    for k in range(1, 11):
        QTest.mouseMove(ed, QPoint(a.x() + (b.x() - a.x()) * k // 10, a.y() + (b.y() - a.y()) * k // 10), 15)
    QTest.mouseRelease(ed, Qt.LeftButton, Qt.NoModifier, b); esperar(2)
    QTest.keyClick(c, Qt.Key_E); esperar(0.4)
    c.paineis.abrir(PAINEL_FILTRO); esperar(0.8)
    caixinha(c.caixa_gravuras_cinza); caixinha(c.caixa_luz_igualar)
    esperar(1)
    ult = (pg.selecao or [{}])[-1]
    escreva(f"p. {n}: áreas {antes} -> {len(pg.selecao or [])}; última {ult.get('tipo')}, {ult.get('origem')}, "
            f"{str(ult.get('pontos', ult))[:150]}; cinza {pg.gravuras_em_tons_de_cinza}, luz {pg.luz_igualar}")
