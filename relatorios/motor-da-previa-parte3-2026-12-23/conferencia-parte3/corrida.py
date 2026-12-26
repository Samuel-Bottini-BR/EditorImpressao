"""O caso mínimo do defeito da miniatura com "Margens iguais": mexer e apertar Ctrl+Z logo em seguida (intervalo de uma pessoa).
Uso: corrida.py <livro> <saida>. Livro comum (sem folha dupla), Automático com tudo ligado menos Dividir, Mágico pro."""
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core import automatico as A
from core.filtros import MAGICO_PRO, PRETO_E_BRANCO
from ui.automatico import _guardiao

saida = Path(sys.argv[2]); saida.mkdir(parents=True, exist_ok=True)
j = janela_com(sys.argv[1]); t = j.tela_conferir
g = j.abrir_o_automatico()
for e in A.ETAPAS:
    it = g.lista.item_da_etapa(e)
    q = Qt.Unchecked if A.NOMES[e].startswith("Dividir") else Qt.Checked
    if it.checkState() != q:
        it.setCheckState(q)
g.radios_de_filtro[MAGICO_PRO].click()
j._fechar_a_janela_do_automatico()
for tarefa in list(_guardiao().tarefas):
    tarefa.wait(600000)
assert j.rodar_o_automatico(esperar=True, perguntar=False)


def viver(s):
    fim = time.monotonic() + s
    while time.monotonic() < fim:
        QCoreApplication.processEvents(); time.sleep(0.005)


def acalmar():
    while True:
        assentar(t, 900)
        m = getattr(t, "_tarefa_das_margens", None)
        if m is None or not m.isRunning():
            viver(0.5)
            if parado(t) and (m is getattr(t, "_tarefa_das_margens", None)):
                return
        viver(0.2)


def conferir(nome):
    acalmar()
    n = len(t.projeto.paginas)
    mini = {i: da_tira(t, i) for i in range(n)}          # antes de fazer o PDF (que mede as margens por conta própria)
    pdf = pdf_de_verdade(t.projeto, set(range(n)), "c")
    r = {i + 1: comparar(mini[i], pdf[i])[:4] for i in range(n)}
    ruins = [i for i in r if r[i][0] > 1]
    print(nome, "| diferentes do PDF:", {i: r[i] for i in ruins} or "nenhuma", flush=True)
    for i in ruins[:2]:
        p = cv2.resize(pdf[i - 1], (round(pdf[i - 1].shape[1] * mini[i - 1].shape[0] / pdf[i - 1].shape[0]), mini[i - 1].shape[0]), interpolation=cv2.INTER_AREA)
        cv2.imwrite(str(saida / f"{nome.split(':')[0]}-p{i}.png"), cv2.resize(np.hstack([cv2.copyMakeBorder(x, 2, 2, 2, 14, cv2.BORDER_CONSTANT, value=(200, 120, 40)) for x in (mini[i - 1], p)]), None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST))


conferir("0: depois do Automático")
t.ir_para_pagina(2); acalmar()
for nome, fazer in (("1: girar e Ctrl+Z, 0,7 s depois", t._girar), ("2: cortar à mão e Ctrl+Z", lambda: t._mover_recorte((0.1, 0.1, 0.8, 0.8))),
                    ("3: girar outra vez e Ctrl+Z", t._girar)):
    fazer(); viver(0.7); t.desfazer()
    conferir(nome)
t._girar(); acalmar(); t._mover_recorte((0.1, 0.1, 0.8, 0.8)); acalmar()
t.desfazer(); viver(0.4); t.desfazer()
conferir("4: girar, cortar, e dois Ctrl+Z seguidos")
t._escolher_filtro(PRETO_E_BRANCO); viver(0.7); t._mover_recorte((0.05, 0.05, 0.9, 0.9)); viver(0.7); t._girar()
conferir("5: três mudanças seguidas")
fechar(j)
