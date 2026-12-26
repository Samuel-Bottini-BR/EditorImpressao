"""Item 2, o caso mínimo do achado das margens: folhas duplas divididas pelo Automático com tudo ligado (Margens iguais também).
Uma situação por vez, do mesmo ponto de partida; em cada uma, todas as miniaturas contra o PDF. Uso: corrida_duplas.py <livro> <saida>"""
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core import automatico as A
from core.filtros import MAGICO_PRO
from ui.automatico import _guardiao

saida = Path(sys.argv[2]); saida.mkdir(parents=True, exist_ok=True)
j = janela_com(sys.argv[1]); t = j.tela_conferir
g = j.abrir_o_automatico()
for e in A.ETAPAS:
    it = g.lista.item_da_etapa(e)
    if it.checkState() != Qt.Checked:
        it.setCheckState(Qt.Checked)
g.radios_de_filtro[MAGICO_PRO].click()
j._fechar_a_janela_do_automatico()
for tarefa in list(_guardiao().tarefas):
    tarefa.wait(600000)
assert j.rodar_o_automatico(esperar=True, perguntar=False)
assentar(t, 900)


def viver(s):
    fim = time.monotonic() + s
    while time.monotonic() < fim:
        QCoreApplication.processEvents(); time.sleep(0.005)


def conferir(nome):
    assentar(t, 900, nome)
    n = len(t.projeto.paginas)
    minis = {i: da_tira(t, i) for i in range(n)}          # antes de fazer o PDF (que mede as margens por conta própria)
    pdf = pdf_de_verdade(t.projeto, set(range(n)), "c")
    ruins = {}
    for i in range(n):
        m = minis[i]; c = comparar(m, pdf[i])
        if c[0] > 0.5:
            ruins[i + 1] = (c[:3], m.shape[:2], c[4].shape[:2], pdf[i].shape[:2])
            cv2.imwrite(str(saida / f"{nome[:1]}-p{i + 1}-figurinha.png"), m)
            cv2.imwrite(str(saida / f"{nome[:1]}-p{i + 1}-pdf.png"), cv2.resize(pdf[i], (round(pdf[i].shape[1] * 150 / pdf[i].shape[0]), 150), interpolation=cv2.INTER_AREA))
    print(nome, "| diferentes do PDF:", ruins or "nenhuma", flush=True)


t.ir_para_pagina(2); conferir("0: depois do Automático")
if len(sys.argv) < 4:                                  # com "reabrir": só o caso 4, e depois reabre o livro
    t._girar_so_a_pagina(90); viver(0.7); t.desfazer(); conferir("1: girar a página 3 e um Ctrl+Z, 0,7 s depois")
    t._girar_so_a_pagina(90); assentar(t, 900); t.desfazer(); conferir("2: girar, esperar tudo, um Ctrl+Z")
    t._girar_so_a_pagina(90); assentar(t, 900); t._girar_so_a_pagina(90); t.desfazer(); t.desfazer(); conferir("3: girar, esperar, girar, dois Ctrl+Z")
t._girar_so_a_pagina(90); t._mover_da_tira(1, 5); assentar(t, 900); t.desfazer(); t.desfazer(); conferir("4: girar a 3, mudar a 2 de lugar, esperar, dois Ctrl+Z seguidos")
if len(sys.argv) > 3:
    fechar(j)
    j = janela_com(sys.argv[1]); t = j.tela_conferir
    print("reaberto, páginas:", len(t.projeto.paginas), flush=True)
    t.ir_para_pagina(2); conferir("6: o livro reaberto"); fechar(j); raise SystemExit
t._escolher_filtro("preto_e_branco"); assentar(t, 900); t._escolher_filtro(MAGICO_PRO); conferir("5: depois, trocar o filtro da página 3 e voltar")
fechar(j)
