"""Item 4: o PDF de um livro, feito depois de ver o livro todo na tela ("Todas as páginas" rolada até o fim: no programa de agora
a guarda no disco fica cheia). Grava a soma dos pontos de cada página do arquivo. Uso: pdf_igual.py <livro> <etapas> <filtro> <saida.json>"""
import hashlib
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core import automatico as A
from core.filtros import NOMES_AMIGAVEIS
from ui.automatico import _guardiao

livro, etapas, filtro, saida = Path(sys.argv[1]), sys.argv[2].split(","), sys.argv[3], Path(sys.argv[4])
etapa_de = {v: k for k, v in A.NOMES.items()}
querem = {etapa_de[e] for e in etapas}
j = janela_com(livro); t = j.tela_conferir
g = j.abrir_o_automatico()
for e in A.ETAPAS:
    it = g.lista.item_da_etapa(e); q = Qt.Checked if e in querem else Qt.Unchecked
    if it.checkState() != q:
        it.setCheckState(q)
g.radios_de_filtro[{v: k for k, v in NOMES_AMIGAVEIS.items()}[filtro]].click()
j._fechar_a_janela_do_automatico()
for tarefa in list(_guardiao().tarefas):
    tarefa.wait(600000)
assert j.rodar_o_automatico(esperar=True, perguntar=False)
assentar(t, 1800)
t.miniaturas.botao_ver_todas.click()
barra = t.todas.rolagem.verticalScrollBar()
while True:
    assentar(t, 1800)
    if barra.value() >= barra.maximum():
        break
    barra.setValue(barra.value() + t.todas.rolagem.viewport().height())
t.todas.voltar.emit()
guardados = 0
try:
    from core import paginas_guardadas as G
    G.esperar_gravacoes(60)
    guardados = len(list(G.raiz().glob("*/*.pagina")))
except ImportError:
    pass
n = len(t.projeto.paginas)
pdf = pdf_de_verdade(t.projeto, set(range(n)), livro.stem)
somas = {i + 1: [list(im.shape), hashlib.blake2b(im.tobytes(), digest_size=12).hexdigest()] for i, im in pdf.items()}
saida.write_text(json.dumps({"guardados no disco": guardados, "paginas": somas}), encoding="utf-8")
print(livro.name, "páginas", n, "guardados", guardados, flush=True)
fechar(j)
