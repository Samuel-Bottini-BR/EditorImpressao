"""Item 2: (1) várias mudanças seguidas, sem esperar o desenho; (2) mudar e já ir para outra página; (3) folhas duplas
divididas pelo Automático, uma página girada sozinha e uma mudada de lugar. Uso: rapido.py <livro> <livro de folhas duplas> <saida>"""
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core import automatico as A
from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO
from ui.automatico import _guardiao

saida = Path(sys.argv[3]); saida.mkdir(parents=True, exist_ok=True)
linhas = []


def tudo_igual(t, passo):
    assentar(t, 900, passo)
    n = len(t.projeto.paginas)
    pdf = pdf_de_verdade(t.projeto, set(range(n)), "r")
    tira = {i: da_tira(t, i) for i in range(n)}
    t.miniaturas.botao_ver_todas.click(); assentar(t, 900)
    fila = []
    for i in range(n):
        if i not in pdf:
            continue
        g = da_grade(t, i)
        a, b = comparar(tira[i], pdf[i]), comparar(g, pdf[i])
        linhas.append({"passo": passo, "pagina": i + 1, "tira": a[:4], "grade": b[:4]})
        print(json.dumps(linhas[-1], ensure_ascii=False), flush=True)
        fila += [g, a[4], np.full((8, 14, 3), 255, np.uint8)]
    h = max(x.shape[0] for x in fila)
    fila = [cv2.copyMakeBorder(x, 0, h - x.shape[0], 0, 4, cv2.BORDER_CONSTANT, value=(200, 120, 40)) for x in fila]
    meio = len(fila) // 6 * 3
    a, b = np.hstack(fila[:meio]), np.hstack(fila[meio:])
    w = max(a.shape[1], b.shape[1])
    cv2.imwrite(str(saida / f"{passo.split(' ')[0]}.png"), np.vstack([cv2.copyMakeBorder(x, 0, 10, 0, w - x.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for x in (a, b)]))
    t.todas.voltar.emit(); QCoreApplication.processEvents()


j = janela_com(sys.argv[1]); t = j.tela_conferir
t.ir_para_pagina(3)
for f in (MAGICO_PRO, PRETO_E_BRANCO, MELHORAR, MAGICO_PRO):
    t._escolher_filtro(f)
    for _ in range(20):
        QCoreApplication.processEvents(); time.sleep(0.005)
t._mover_recorte((0.1, 0.1, 0.8, 0.9)); t._girar(); t.desfazer(); t.desfazer(); t.refazer()
t.ir_para_pagina(5); t._escolher_filtro(PRETO_E_BRANCO); t.ir_para_pagina(7); t._escolher_filtro(MELHORAR); t._girar(); t.ir_para_pagina(0)
tudo_igual(t, "rapido (sem esperar)")
fechar(j)

j = janela_com(sys.argv[2]); t = j.tela_conferir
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
print("páginas depois de dividir:", len(t.projeto.paginas), flush=True)
tudo_igual(t, "dividido (Automático com tudo ligado, Mágico pro)")
t.ir_para_pagina(2)
t._girar_so_a_pagina(90) if len(t.projeto.paginas) > 4 else None
t._mover_da_tira(1, 5)
tudo_igual(t, "mudado (uma página girada sozinha e outra mudada de lugar)")
t.desfazer(); t.desfazer()
tudo_igual(t, "desfeito (as duas)")
(saida / "numeros.json").write_text(json.dumps(linhas, ensure_ascii=False, indent=1), encoding="utf-8")
fechar(j)
