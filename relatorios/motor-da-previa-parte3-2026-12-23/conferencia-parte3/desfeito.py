"""Item 2, a página 3 do passo "desfeito": o PDF e a página grande (e a miniatura, no programa de agora) antes de mexer, depois de
girar só a página, e depois de desfazer. Roda nos dois programas. Uso: desfeito.py <livro de folhas duplas> <saida>"""
import copy
import hashlib
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core import automatico as A
from core.filtros import MAGICO_PRO
from ui.automatico import _guardiao

saida = Path(sys.argv[2]); saida.mkdir(parents=True, exist_ok=True)
SEM_MARGENS = len(sys.argv) > 3 and sys.argv[3] == "sem-margens"
j = janela_com(sys.argv[1]); t = j.tela_conferir
g = j.abrir_o_automatico()
for e in A.ETAPAS:
    it = g.lista.item_da_etapa(e)
    q = Qt.Unchecked if SEM_MARGENS and A.NOMES[e] == "Margens iguais" else Qt.Checked
    if it.checkState() != q:
        it.setCheckState(q)
g.radios_de_filtro[MAGICO_PRO].click()
j._fechar_a_janela_do_automatico()
for tarefa in list(_guardiao().tarefas):
    tarefa.wait(600000)
assert j.rodar_o_automatico(esperar=True, perguntar=False)
soma = lambda im: hashlib.blake2b(im.tobytes(), digest_size=5).hexdigest() + str(im.shape[:2])


def composta(grande):
    """A página grande posta como sai no PDF pela conta da tela (a mesma nos dois programas: "Duas lado a lado", antes/depois)."""
    c = t._como_sai_no_pdf(limitar(grande), 2)
    return c if c.ndim == 3 else cv2.cvtColor(c, cv2.COLOR_GRAY2BGR)


def limitar(im):
    return t.previas.ja_pronta(2, t._dpi_atual)


def foto(nome):
    t.ir_para_pagina(2)
    assentar(t, 900, nome)
    esperar(lambda: t.previas.ja_pronta(2, t._dpi_atual) is not None, 300)
    grande = t.previas.ja_pronta(2, t.projeto.qualidade_dpi)
    grande = grande if grande is not None else t.previas.ja_pronta(2, t._dpi_atual)
    pdf = pdf_de_verdade(t.projeto, set(range(len(t.projeto.paginas))), "d")[2]
    p, f = t.projeto.paginas[2], t.projeto.folhas[t.projeto.paginas[2].folha]
    campos = {k: str(v)[:80] for k, v in {**{"p." + a: b for a, b in vars(p).items()}, **{"f." + a: b for a, b in vars(f).items()}}.items()}
    mini = comparar(da_tira(t, 2), pdf)[:4]
    print(nome, json.dumps({"pdf": soma(pdf), "grande": soma(grande), "miniatura x pdf": mini,
                            "página grande no lugar dela x pdf": comparar(composta(grande), pdf)[:4], "recorte": p.recorte, "angulo": p.angulo_manual,
                            "folha angulo": f.angulo_detectado}, ensure_ascii=False, default=str), flush=True)
    cv2.imwrite(str(saida / f"{nome}-pdf.png"), cv2.resize(pdf, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA))
    cv2.imwrite(str(saida / f"{nome}-tela.png"), cv2.resize(grande, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA))
    return campos


a = foto("1-antes")
t._girar_so_a_pagina(90)
t._mover_da_tira(1, 5)
assentar(t)
b = foto("2-girada-e-outra-mudada-de-lugar")
t.desfazer()
t.desfazer()
c = foto("3-desfeita")
print("campos diferentes entre antes e desfeita:", {k: (a[k], c[k]) for k in a if a[k] != c[k]}, flush=True)
fechar(j)
j = janela_com(sys.argv[1]); t = j.tela_conferir
foto("4-reaberta")
fechar(j)
