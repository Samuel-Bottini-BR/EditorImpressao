"""Item 2: num livro de oito páginas, uma mudança por vez, desfazer e refazer; a miniatura da tira e a figurinha de "Todas as
páginas" contra o arquivo do PDF, gravado de novo depois de cada passo. Uso: mudancas.py <livro> <saida>"""
import json
import sys
from pathlib import Path

from comum import *  # noqa: F403

from core.filtros import MAGICO_PRO, MELHORAR, PRETO_E_BRANCO
from core.selecao import MAO, PINTAR, retangulo

livro, saida = Path(sys.argv[1]), Path(sys.argv[2])
saida.mkdir(parents=True, exist_ok=True)
j = janela_com(livro)
t = j.tela_conferir
PAG = 3
linhas, n = [], [0]


def conferir(passo, paginas=(PAG,)):
    assentar(t, 600, passo)
    n[0] += 1
    pdf = pdf_de_verdade(t.projeto, set(paginas), f"p{n[0]}")
    tira = {i: da_tira(t, i) for i in paginas}
    t.miniaturas.botao_ver_todas.click()
    assentar(t, 600, passo + " (grade)")
    for i in paginas:
        g = da_grade(t, i)
        a, b = comparar(tira[i], pdf[i]), comparar(g, pdf[i])
        linhas.append({"passo": passo, "pagina": i + 1, "tira": a[:4], "grade": b[:4],
                       "filtro": t.projeto.paginas[i].filtro})
        print(json.dumps(linhas[-1], ensure_ascii=False), flush=True)
        fila = [cv2.copyMakeBorder(x, 0, max(0, a[4].shape[0] - x.shape[0]), 0, 12, cv2.BORDER_CONSTANT, value=(200, 120, 40)) for x in (tira[i], g, a[4])]
        h = max(f.shape[0] for f in fila)
        fila = [cv2.copyMakeBorder(f, 0, h - f.shape[0], 0, 0, cv2.BORDER_CONSTANT) for f in fila]
        cv2.imwrite(str(saida / f"{n[0]:02d}-p{i + 1}.png"), np.hstack(fila))
    t.todas.voltar.emit()
    QCoreApplication.processEvents()


def marcar():
    """Um pedaço pintado de branco na página, pelo caminho do editor de marcar (o mesmo que o mouse chama ao soltar)."""
    t.escolher_ferramenta("mao")
    assentar(t, 300, "marcar")
    t.editor_selecao.selecao.acrescentar(retangulo(0.2, 0.3, 0.8, 0.6, tipo=PINTAR, origem=MAO))
    t._selecao_mudou()


t.ir_para_pagina(PAG)
conferir("como abriu")
passos = [
    ("filtro Mágico pro", lambda: t._escolher_filtro(MAGICO_PRO)),
    ("filtro Preto e branco", lambda: t._escolher_filtro(PRETO_E_BRANCO)),
    ("força mais escura", lambda: t._escolher_forca("mais_escuro")),
    ("corte à mão", lambda: t._mover_recorte((0.12, 0.10, 0.85, 0.80))),
    ("ângulo à mão, 3 graus", lambda: t._mudar_o_angulo(PAG, {"angulo_manual": 3.0}, "ângulo", "ângulo {n}")),
    ("girar", lambda: t._girar()),
    ("mover e diminuir o conteúdo", lambda: t._gravar_o_conteudo(0.7, (0.1, 0.08), "mover")),
    ("apagar um pedaço", marcar),
]
for nome, fazer in passos:
    fazer()
    conferir(nome)
for _ in range(3):
    t.desfazer()
conferir("desfazer três vezes")
for _ in range(2):
    t.refazer()
conferir("refazer duas vezes")
t.refazer()
conferir("refazer a última (o pedaço apagado)")
while t.acoes.pode_desfazer:
    t.desfazer()
conferir("desfazer tudo")
t._escolher_filtro(MELHORAR)
t._filtro_em_todas()
conferir("Melhorar em todas", range(len(t.projeto.paginas)))
(saida / "numeros.json").write_text(json.dumps(linhas, ensure_ascii=False, indent=1), encoding="utf-8")
fechar(j)
