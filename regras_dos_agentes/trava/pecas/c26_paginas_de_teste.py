"""Peça 26: a ordem que muda arquivo do programa tem a seção "## Páginas de teste", uma página do `gabarito/lista.json` por
linha, dizendo se muda ("- palatino_p005: não deve mudar") (D-997). Pega o E26. Teste:
tests/test_trava_c26_paginas_de_teste.py."""

from __future__ import annotations

import json
import re

from ..comum import entrada_do_gancho as eg
from ..comum import programa
from ..comum.ordem_lida import linhas
from ..comum.recusa import Recusa

NUMERO = 26
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)
GABARITO = "gabarito/lista.json"
CAMPO = "Páginas de teste"
LINHA = re.compile(r"^- `?([\w.-]+)`?\s*:\s*(.*\bmud\w*.*)$", re.I)


def paginas_do_gabarito(raiz) -> set[str]:
    """Os nomes das páginas do gabarito (a chave "paginas" da lista); `OSError`/`ValueError` sobem (a peça 4 recusa)."""
    return set(json.loads((raiz / GABARITO).read_text(encoding="utf-8")).get("paginas", {}))


def conferir(ctx) -> list[Recusa]:
    """As recusas da ordem que muda o programa sem as páginas de teste certas."""
    o = ctx.ordem
    if o is None or not programa.muda_o_programa(o.lista("Pode mexer").caminhos):
        return []
    corpo = o.campos.get(CAMPO)
    if corpo is None or not linhas(corpo):
        return [Recusa(NUMERO, f"a ordem muda arquivo do programa e não tem a seção \"## {CAMPO}\"",
                       "uma página do gabarito por linha, dizendo se deve mudar (\"- palatino_p005: não deve mudar\")")]
    existem = paginas_do_gabarito(ctx.raiz)
    recusas, achadas = [], 0
    for l in linhas(corpo):
        m = LINHA.match(l.strip())
        if not m:
            recusas.append(Recusa(NUMERO, f"{CAMPO}: a linha \"{l.strip()[:60]}\" não é \"- <página>: deve mudar | não "
                                          "deve mudar\""))
        elif m.group(1) not in existem:
            recusas.append(Recusa(NUMERO, f"{CAMPO}: a página {m.group(1)} não está em {GABARITO}"))
        else:
            achadas += 1
    if not recusas and not achadas:
        recusas.append(Recusa(NUMERO, f"{CAMPO}: nenhuma página do gabarito"))
    return recusas
