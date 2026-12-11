"""Peça 13: conserto de imagem (Pode mexer com etiqueta de imagem) cita uma página do gabarito (D-890). Pega o E26.
Teste: tests/test_trava_c13_pagina_do_gabarito.py."""

from __future__ import annotations

import json
import re

from ... import tabela_arquivos
from ..comum import entrada_do_gancho as eg
from ..comum.recusa import Recusa

NUMERO = 13
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)
GABARITO = "gabarito/lista.json"


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None or not o.conserto:
        return []
    tags, _ = tabela_arquivos.etiquetas_do_trabalho(o.lista("Pode mexer").caminhos, ctx.raiz)
    if "IMG" not in tags:
        return []
    arquivo = ctx.raiz / GABARITO
    paginas = json.loads(arquivo.read_text(encoding="utf-8")).get("paginas", {}) if arquivo.exists() else {}
    if not any(re.search(rf"\b{re.escape(p)}\b", o.corpo) for p in paginas):
        return [Recusa(NUMERO, "conserto de imagem sem página do gabarito",
                       f"falta o passo antes: cite uma página de {GABARITO}, como palatino_p005 (D-890)")]
    return []
