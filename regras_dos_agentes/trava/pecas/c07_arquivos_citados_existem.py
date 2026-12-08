"""Peça 7: o arquivo que a ordem cita no Pode mexer, no Guia e nas Cópias existe (na cópia ou na pasta principal); o novo
leva `novo:`; no Guia valem também `<commit>:<caminho>` e `https://…`. Pega o E29. Teste:
tests/test_trava_c07_arquivos_citados_existem.py."""

from __future__ import annotations

import re
from pathlib import Path

from ... import conversa_com_o_git as git
from ..comum import caminhos
from ..comum import entrada_do_gancho as eg
from ..comum.ordem_lida import linhas
from ..comum.recusa import Recusa

NUMERO = 7
MOMENTOS = (eg.ABRIR_AGENTE, eg.PODE)
CAMPOS_COM_ARQUIVOS = ("Pode mexer", "Guia de leitura", "Todas as cópias conhecidas")
ITEM = re.compile(r"^\s*[-*]\s+`([^`]+)`")
NO_COMMIT = re.compile(r"^([\w./-]+):([^:]+)$")


def _existe(caminho: str, lugares: list[Path]) -> bool:
    caminho = caminho.rstrip("/")
    if "*" in caminho:
        return any(any(p.glob(caminho)) for p in lugares)
    return any((p / caminho).exists() for p in lugares)


def conferir(ctx) -> list[Recusa]:
    o = ctx.ordem
    if o is None:
        return []
    copia = o.cabecalho().copia
    lugares = [ctx.raiz] + ([Path(copia)] if copia and Path(copia).is_absolute() and Path(copia).is_dir() else [])
    recusas = []
    for campo in CAMPOS_COM_ARQUIVOS:
        for linha in linhas(o.campos[campo]):
            m = ITEM.match(linha)
            if not m:
                continue
            item = m.group(1).strip()
            if item.lower().startswith(caminhos.PREFIXO_NOVO):
                continue
            if campo == "Guia de leitura" and re.match(r"^https?://\S+$", item):
                continue
            if campo == "Guia de leitura" and NO_COMMIT.match(item) and not re.match(r"^[A-Za-z]:", item):
                ref, caminho = NO_COMMIT.match(item).groups()
                if not git.existe_no_commit(ctx.raiz, ref, caminho):
                    recusas.append(Recusa(NUMERO, f"{campo}: o git não acha {caminho} em {ref}"))
                continue
            limpo, _, problema = caminhos.caminho_da_lista(item)
            if problema is None and not _existe(limpo, lugares):
                recusas.append(Recusa(NUMERO, f"{campo}: o arquivo {limpo} não existe na cópia nem na pasta principal",
                                      "arquivo que ainda vai nascer leva \"novo:\" na frente"))
    return recusas
