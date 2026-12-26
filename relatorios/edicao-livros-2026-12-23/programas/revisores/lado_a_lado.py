"""A ligação "página do PDF -> metade da folha do scan" para os programas dos revisores desta pasta (`o_que_sumiu.py`,
`perda_junto_do_texto.py`, `cortadas_a_mao.py`).

Os três importam `metade`, `onde` e `livro` de um arquivo com este nome; no ramo do revisor do Problema social a conta era a
daquele livro. Aqui ela vem do mapa que o meu piloto grava (`mapas/<nome>-<variante>.json`: [página, folha, lado]) e do lugar
da lombada do projeto guardado, e por isso serve para todos os livros. Quem diz qual livro é o `rodar.sh`, por REV_MAPA e
REV_PROJETO. Só lê.
"""
import json
import os

import fitz

MAIS = 0.05      # parte da largura da folha mostrada além da lombada
_mapa = {n: (f, l) for n, f, l in json.load(open(os.environ["REV_MAPA"], encoding="utf-8"))}
_projeto = json.load(open(os.environ["REV_PROJETO"], encoding="utf-8"))
_corte = {k + 1: (f.get("posicao_corte") or 0.5) for k, f in enumerate(_projeto["folhas"])}
_lado = {}


def onde(n):
    """(folha, 'esq'/'dir') de onde saiu a página n do PDF; (0, '') se ela é em branco ou inserida."""
    f, l = _mapa.get(n, (0, ""))
    l = {"esquerda": "esq", "direita": "dir", "inteira": "inteira"}.get(l, "")
    return (f, l) if l and f else (0, "")


def metade(p, lado):
    """O retângulo da metade da folha, com a sobra do lado da lombada."""
    r, c = p.rect, _corte.get(p.number + 1, 0.5)
    if lado == "inteira":
        return r
    if lado == "esq":
        return fitz.Rect(r.x0, r.y0, r.x0 + r.width * (c + MAIS), r.y1)
    return fitz.Rect(r.x0 + r.width * (c - MAIS), r.y0, r.x1, r.y1)


def livro(n):
    """O número impresso não é usado aqui (o numeros_mosaico.py confere)."""
    return "?"


def a_mao():
    """As páginas do PDF cuja página do programa tem o corte feito à mão ('cortar' em mexida_a_mao), pelo projeto guardado."""
    metades = {}
    for pag in _projeto["paginas"]:
        if "cortar" in (pag.get("mexida_a_mao") or []):
            metades[(pag["folha"] + 1, pag["metade"][:3])] = True
    return [n for n in sorted(_mapa) if onde(n) in metades or (onde(n)[0], onde(n)[1][:3]) in metades]
