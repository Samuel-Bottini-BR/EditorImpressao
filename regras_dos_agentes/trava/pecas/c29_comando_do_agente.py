"""Peça 29: o comando de um agente (Bash, PowerShell) que manda trabalho para o ramo único no GitHub, ou que cita a pasta
principal fora da cópia dele, é barrado na hora (D-991). A lista exata do que barra está em `BARRA`. Pega o E20. Teste:
tests/test_trava_c29_comando_do_agente.py."""

from __future__ import annotations

import re
import shlex

from ..comum import entrada_do_gancho as eg
from ..comum.ordens_que_contam import RAMO_UNICO
from ..comum.recusa import Recusa

NUMERO = 29
MOMENTOS = (eg.COMANDO,)
# O que barra, sem ambiguidade (D-991: "essa trava nova não pode ficar ambigua"). Só o comando de um agente (o gancho
# traz o `agent_id`); o da gerente passa.
BARRA = (
    "1. um `git push` em qualquer lugar do comando (também dentro de `sh -c`, `bash -c`, `powershell -Command`, ou com "
    "`git -C <pasta>` e `git -c x=y` antes) com `--all` ou `--mirror`, ou com um destino que é o ramo único: "
    f"`{RAMO_UNICO}`, `HEAD:{RAMO_UNICO}`, `<qualquer>:{RAMO_UNICO}`, `:{RAMO_UNICO}`, `refs/heads/{RAMO_UNICO}`, com ou "
    "sem `+` na frente;",
    "2. um caminho da pasta principal escrito no comando (em qualquer forma: `D:\\programas\\EditorImpressao`, "
    "`D:/programas/EditorImpressao`, `/d/programas/EditorImpressao`, `/mnt/d/programas/EditorImpressao`, maiúsculas ou "
    "minúsculas) que não está dentro da cópia de trabalho da ordem do agente; só o Python da pasta principal (`.venv/`) "
    "passa. Isso barra também o comando que só lê a pasta principal: ler, o agente lê com as ferramentas de ler, ou pelo "
    "git a partir da cópia dele.",
)
GIT_PUSH = re.compile(r"\bgit(?:\.exe)?\b(?:\s+(?:-C\s+\S+|-c\s+\S+|--[\w-]+(?:=\S+)?))*\s+push\b([^;&|\n]*)", re.I)
FIM_DO_CAMINHO = r"(?=$|[/\s\"'`;|&<>)(,])"


def _forma(texto: str) -> str:
    """O texto do jeito único de comparar caminho: "/" no lugar de "\\", minúsculas, e `/d/` e `/mnt/d/` como `d:/`."""
    t = texto.replace("\\\\", "/").replace("\\", "/").lower()
    return re.sub(r"(?<![\w:./-])/(?:mnt/)?([a-z])/", r"\1:/", t)


def push_ao_ramo_unico(comando: str) -> str | None:
    """O `git push` do comando que vai ao ramo único (ou `--all`/`--mirror`), ou None."""
    for m in GIT_PUSH.finditer(comando):
        try:
            partes = shlex.split(m.group(1).replace("\\", "/"), posix=True)
        except ValueError:
            partes = m.group(1).split()
        for parte in (p.strip("\"'`") for p in partes):
            if parte in ("--all", "--mirror"):
                return m.group(0).strip()
            if parte.startswith("-"):
                continue
            destino = parte.rsplit(":", 1)[-1].lstrip("+").removeprefix("refs/heads/")
            if destino.lower() == RAMO_UNICO.lower():
                return m.group(0).strip()
    return None


def caminhos_fora_da_copia(comando: str, raiz, copia: str | None) -> list[str]:
    """Os caminhos da pasta principal escritos no comando que não estão dentro da cópia (nem no `.venv/` dela)."""
    principal = _forma(str(raiz)).rstrip("/")
    dentro = _forma(copia).rstrip("/") if copia else None
    saida = []
    for m in re.finditer(re.escape(principal) + FIM_DO_CAMINHO + r"[^\s\"'`;|&<>)(,]*", _forma(comando)):
        c = m.group(0).rstrip("/")
        resto = c[len(principal):].lstrip("/")
        if dentro and (c == dentro or c.startswith(dentro + "/")):
            continue
        if resto == ".venv" or resto.startswith(".venv/"):
            continue
        saida.append(m.group(0))
    return saida


def conferir(ctx) -> list[Recusa]:
    """As recusas do comando de um agente (o push ao ramo único; a pasta principal fora da cópia)."""
    e = ctx.entrada
    if e is None or not e.agent_id:
        return []                                           # a gerente não é conferida aqui
    recusas = []
    push = push_ao_ramo_unico(e.texto)
    if push:
        recusas.append(Recusa(NUMERO, f"o agente manda trabalho para o ramo único ({push[:80]})",
                              "o agente guarda só no ramo da linha \"Ramo:\" da ordem dele (D-991)"))
    copia = ctx.ordem.cabecalho().copia if ctx.ordem is not None else None
    fora = caminhos_fora_da_copia(e.texto, ctx.raiz, copia)
    if fora:
        recusas.append(Recusa(NUMERO, f"o comando do agente cita a pasta principal fora da cópia dele ({fora[0][:80]})",
                              "o agente trabalha só na cópia da ordem dele; ler, com as ferramentas de ler (D-991)"))
    return recusas
