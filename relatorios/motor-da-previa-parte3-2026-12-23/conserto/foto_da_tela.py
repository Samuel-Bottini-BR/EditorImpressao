"""Item 1 da ordem 2 (30/12/2026): a tela de editar de hoje, com "Letras com a cor delas" falhando na página 66 do Palatino.

Nenhuma janela aparece: o Qt desenha fora do Windows (offscreen), com as letras da pasta de fontes do Windows (QT_QPA_FONTDIR), e a
foto é a própria janela desenhada (grab). O caminho da página: Automático só nela (endireitar, cortar, Preto e branco), e depois a
caixinha "Letras com a cor delas". O erro é PEÇA DE MENTIRA (a DLL devolvendo "faltou memória").

Uso: foto_da_tela.py <livro.pdf> <pasta de saída> <página, contando de 1> certa|com-erro   (CONF_CODIGO e CONF_DADOS como em comum.py)
Um processo por foto. Grava tela-<qual>.png, pagina-<qual>.png e area.json (onde a página e a faixa de baixo estão na foto)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "conferencia-parte3"))
from comum import *  # noqa: F403, E402

from core import automatico as A  # noqa: E402
from core import st_ferramentas as st  # noqa: E402

livro, pasta, n, qual = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]) - 1, sys.argv[4]
j = janela_com(livro, 1536, 824)
t = j.tela_conferir
if getattr(j, "medida_ao_abrir", None) is not None:
    j.medida_ao_abrir.cancelar()            # a medida do livro todo não interessa à foto
j.rodar_o_automatico(pedido=A.Pedido([A.ENDIREITAR, A.CORTAR, A.LIMPAR],
                                     {"endireitar": True, "cortar_bordas": True, "filtro_padrao": "preto_e_branco"}, paginas=[n]),
                     perguntar=False, esperar=True)
t._ir_do_para_revisar(n)
assentar(t)
areas = {}


def foto(nome):
    assentar(t)
    for _ in range(80):
        QCoreApplication.processEvents()
        time.sleep(0.02)
    j.grab().save(str(pasta / f"tela-{nome}.png"))
    cv2.imwrite(str(pasta / f"pagina-{nome}.png"), t.previas.em_tamanho_real(n, pedir=False))
    for chave, w in (("pagina", t.vista_da_pagina), ("faixa", t.faixa), ("bolinha", t.bolinha_da_pagina)):
        p = w.mapTo(j, w.rect().topLeft())
        areas[chave] = [p.x(), p.y(), w.width(), w.height()]
    areas["avisos " + nome] = [a.titulo for a in t._avisos_da_vez()]


def ligar(sim):
    t._registrar("ajuste_filtro", "pagina", [n], {"letras_com_a_cor": sim}, "prova")


chamadas = []
if qual == "com-erro":
    verdadeira = st.BibliotecaScanTailor.funcao
    st.BibliotecaScanTailor.funcao = lambda self, f: (
        (lambda *_a: chamadas.append(1) or st.ERRO_MEMORIA) if f == "st_ferramentas_cores" else verdadeira(self, f))
ligar(True)
foto(qual)
assert bool(chamadas) == (qual == "com-erro"), chamadas
(pasta / "area.json").write_text(json.dumps(areas, ensure_ascii=False), encoding="utf-8")
print(areas, flush=True)
fechar(j)
