"""Peça 29: o comando de um agente (Bash, PowerShell) que manda trabalho para o ramo único, que cita a pasta principal
fora da cópia dele, ou que roda na pasta principal fora da cópia, é barrado na hora (D-991). A lista está em `BARRA`.
Pega o E20 e o E15. Teste: tests/test_trava_c29_comando_do_agente.py."""

from __future__ import annotations

import re
import shlex

from ..comum import entrada_do_gancho as eg
from ..comum.pasta_do_comando import dentro, forma, pastas_onde_roda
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
    "3. o comando que roda na pasta principal fora da cópia da ordem do agente, mesmo sem o caminho escrito (volta 4, "
    "D-1035): a pasta onde roda é o `cwd` da entrada do gancho (o agente começa na pasta da conversa principal e o `cd` "
    "não dura de um comando para o outro, documentação dos agentes), mudada por cada `cd` do comando (e `pushd`, "
    "`Set-Location`, subshell, `bash -c`, `git -C`); a pasta que não dá para saber (um `cd` para variável) também barra. "
    "O agente começa cada comando com `cd <a cópia dele> &&`.",
)
# O `git` pode vir com o caminho inteiro entre aspas (`"C:\Program Files\Git\cmd\git.exe" push`): a aspa que fecha o
# nome do programa conta como fim dele (conferência da volta 3, achado 5).
GIT_PUSH = re.compile(r"\bgit(?:\.exe)?\b[\"']?(?:\s+(?:-C\s+\S+|-c\s+\S+|--[\w-]+(?:=\S+)?))*\s+push\b([^;&|\n]*)",
                      re.I)
FIM_DO_CAMINHO = r"(?=$|[/\s\"'`;|&<>)(,])"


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
    principal = forma(str(raiz)).rstrip("/")
    saida = []
    for m in re.finditer(re.escape(principal) + FIM_DO_CAMINHO + r"[^\s\"'`;|&<>)(,]*", forma(comando)):
        c = m.group(0).rstrip("/")
        resto = c[len(principal):].lstrip("/")
        if copia and dentro(c, copia):
            continue
        if resto == ".venv" or resto.startswith(".venv/"):
            continue
        saida.append(m.group(0))
    return saida


def pasta_fora_da_copia(comando: str, cwd: str | None, raiz, copia: str | None) -> str | None:
    """A primeira pasta onde uma parte do comando roda que está na pasta principal e fora da cópia (o item 3 de `BARRA`),
    "?" se não dá para saber onde uma parte roda, ou None. Sem o `cwd` na entrada, a pasta de antes do primeiro `cd`
    não se sabe e não conta (só o que o texto diz; ressalva da volta 4)."""
    for pasta in pastas_onde_roda(comando, cwd):
        if pasta is None:
            if cwd:
                return "?"
        elif dentro(pasta, str(raiz)) and not (copia and dentro(pasta, copia)):
            return pasta
    return None


def conferir(ctx) -> list[Recusa]:
    """As recusas do comando de um agente (o push ao ramo único; a pasta principal fora da cópia, escrita ou onde ele
    roda)."""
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
    pasta = pasta_fora_da_copia(e.texto, e.cwd, ctx.raiz, copia)
    if pasta == "?":
        recusas.append(Recusa(NUMERO, "não deu para saber em que pasta o comando do agente roda (um `cd` para uma "
                                      "variável ou um caminho calculado)",
                              f"escreva o caminho da pasta no `cd`: `cd \"{copia or 'a cópia da ordem'}\" && ...` (D-991)"))
    elif pasta:
        recusas.append(Recusa(NUMERO, f"o comando do agente roda na pasta principal, fora da cópia dele ({pasta[:80]})",
                              f"comece o comando com `cd \"{copia or 'a cópia da ordem'}\" &&`: o agente começa na pasta da "
                              "conversa principal e o `cd` não dura de um comando para o outro (D-991)"))
    return recusas
