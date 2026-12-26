"""Item 2, duas suspeitas da leitura: a grade aberta com o Dividir escolhido (A) e a página em branco posta à mão na grade (B).
Roda nos dois programas. Uso: grade.py <livro> <saida>"""
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core.filtros import MAGICO_PRO

livro, saida = Path(sys.argv[1]), Path(sys.argv[2])
saida.mkdir(parents=True, exist_ok=True)


def branca(img):
    return None if img is None else round(float(img.mean()), 1)


# A: filtro em todas, depois o Dividir, depois "ver todas"
j = janela_com(livro)
t = j.tela_conferir
print("ferramenta ao abrir: folhas?", t.trabalha_com_folhas, flush=True)
t.ir_para_pagina(2)
t._escolher_filtro(MAGICO_PRO)
t._filtro_em_todas()
assentar(t)
t.miniaturas.botao_ver_todas.click(); assentar(t)
antes = {i: da_grade(t, i) for i in range(4)}
t.todas.voltar.emit(); QCoreApplication.processEvents()
t.escolher_ferramenta("dividir")
assentar(t)
print("no Dividir: folhas?", t.trabalha_com_folhas, flush=True)
for caminho, clicar in (("ver todas", t.miniaturas.botao_ver_todas.click), ("escolher", t.paineis.automatico.botao_escolher.click)):
    clicar(); assentar(t)
    no_dividir = {i: da_grade(t, i) for i in range(4)}
    pdf = pdf_de_verdade(t.projeto, set(range(4)), "div")
    print("A", caminho, json.dumps({f"p{i + 1}": {"fora do Dividir": comparar(antes[i], pdf[i])[:3], "no Dividir": comparar(no_dividir[i], pdf[i])[:3]}
                                    for i in range(4)}, ensure_ascii=False), flush=True)
    t.todas.voltar.emit(); QCoreApplication.processEvents()
fila = []
for i in (2, 3):
    fila += [antes[i], no_dividir[i]]
h = max(x.shape[0] for x in fila)
cv2.imwrite(str(saida / "dividir.png"), np.hstack([cv2.copyMakeBorder(x, 0, h - x.shape[0], 0, 10, cv2.BORDER_CONSTANT, value=(200, 120, 40)) for x in fila]))
fechar(j)

# B: a página em branco posta à mão, a grade aberta antes e depois
j = janela_com(sys.argv[3])
t = j.tela_conferir
assentar(t)
t.miniaturas.botao_ver_todas.click(); assentar(t)
t.todas.voltar.emit(); QCoreApplication.processEvents()
t.ir_para_pagina(2)
t.adicionar_pagina_em_branco(2, True)
assentar(t)
qual = next(i for i, p in enumerate(t.projeto.paginas) if getattr(p, "inserida", 0))
t.miniaturas.botao_ver_todas.click(); assentar(t)
print("B logo depois: tira", branca(da_tira(t, qual)), "grade", branca(da_grade(t, qual)), flush=True)
t.todas.voltar.emit(); QCoreApplication.processEvents()
longe = len(t.projeto.paginas) - 1
t.ir_para_pagina(longe); assentar(t)
t.adicionar_pagina_em_branco(longe, True)       # a lista muda: a tira é remontada, longe da primeira página em branco
assentar(t)
t.miniaturas.botao_ver_todas.click(); assentar(t)
g = da_grade(t, qual)
print("B depois de mexer longe: grade", branca(g), "(255 = branca)", flush=True)
if g is not None:
    cv2.imwrite(str(saida / "branca-na-grade.png"), g)
fechar(j)
j = janela_com(sys.argv[3])
t = j.tela_conferir
assentar(t)
t.miniaturas.botao_ver_todas.click(); assentar(t)
print("B depois de reabrir: tira", branca(da_tira(t, qual)), "grade", branca(da_grade(t, qual)), flush=True)
fechar(j)
