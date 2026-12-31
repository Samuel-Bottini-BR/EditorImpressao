# Lê (sem mudar nada) o corte que o programa usa hoje em cada página de GUARDA["hoje"] e fotografa a ferramenta Cortar em cada
# uma. Serve ao conserto à mão: em vez de um corte novo do zero, parto do de hoje e mexo só no lado que tem o defeito.
# Grava RASCUNHO/justo/hoje.json: {página: {corte: [x0,y0,x1,y1] em fração da folha reta, mm: [largura, altura] da folha}}.
# O corte vem das MESMAS funções do PDF (core.pipeline: _caixa_do_livro; o recorte à mão, se houver, vale como está).
import json
import fitz
from PySide6.QtWidgets import QWidget
from PySide6.QtTest import QTest
from core import pipeline as PL
from core import corte_pelo_conteudo as CC
p = J.projeto
c = J.tela_conferir
if PL.paginas_sem_medida_do_conteudo(p):
    escreva("medindo o conteúdo de", len(PL.paginas_sem_medida_do_conteudo(p)), "páginas")
    PL.medir_conteudo_do_livro(p)
QTest.keyClick(c, Qt.Key_X); esperar(3)
fim = {}
for n in GUARDA["hoje"]:
    pg = p.paginas[n - 1]; f = p.folhas[pg.folha]
    a = PL._caixa_do_livro(f, pg, p)
    corte = mm = None
    if a is not None and a[1] is not None:
        m = a[0].medida
        corte = list(CC.em_fracao(a[1], m.largura, m.altura)); mm = [m.largura * m.mm_por_ponto[0], m.altura * m.mm_por_ponto[1]]
    if pg.recorte is not None:
        corte = list(pg.recorte)
    if corte:
        corte = [corte[0], corte[1], corte[0] + corte[2], corte[1] + corte[3]]
    fim[n] = {"corte": corte, "mm": mm, "a_mao": pg.recorte is not None}
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(2, lambda: False)
    vis = [w for w in J.findChildren(QWidget) if type(w).__name__ == "Visualizador" and w.isVisible()][0]
    foto(vis, RASCUNHO / f"justo/tela-p{n:03d}.png")
(RASCUNHO / "justo").mkdir(exist_ok=True)
(RASCUNHO / "justo/hoje.json").write_text(json.dumps(fim), encoding="utf-8")
escreva(json.dumps(fim))
