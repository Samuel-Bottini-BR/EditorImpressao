"""A pasta onde roda cada parte de um comando de agente (Bash, PowerShell): o `cwd` da entrada do gancho, mudado por cada
`cd` do comando (e os vizinhos: pushd, Set-Location, subshell, `bash -c`, `git -C`); e a regra única de "caminho dentro
de pasta". Pega o E15 (D-991; conferência da volta 3, achado 1). Teste: tests/test_trava_c29_comando_do_agente.py."""

from __future__ import annotations

import posixpath
import re
from pathlib import Path

# Por que existe (documentação dos agentes do Claude Code, lida em 11/12/2026): "A subagent starts in the main
# conversation's current working directory. Within a subagent, `cd` commands don't persist between Bash or PowerShell
# tool calls". E a dos ganchos: o `cwd` da entrada é "Current working directory when the hook is invoked". Então a pasta
# onde um comando de agente roda é o `cwd` (quase sempre a pasta principal) mudado pelos `cd` do próprio comando.
#
# Seguro mexer: as listas de nomes abaixo (acrescentar um vizinho). Arriscado: `partes` (onde o comando se divide) e
# `_destino` (o que é "não deu para saber": nunca vira uma pasta inventada, vira None, e quem chama decide).

MUDAM_A_PASTA = {"cd", "chdir", "pushd", "set-location", "sl", "push-location"}
VOLTAM_A_PASTA = {"popd", "pop-location"}
SHELLS_COM_C = {"bash", "sh", "zsh", "dash"}                     # `bash -c "<comando>"`
POWERSHELLS = {"powershell", "pwsh"}                             # `powershell -Command "<comando>"`
DESCONHECIDA = None                                              # a pasta que não deu para saber


def forma(texto: str) -> str:
    """O caminho do jeito único de comparar: "/" no lugar de "\\", minúsculas, e `/d/` e `/mnt/d/` como `d:/`."""
    t = texto.replace("\\\\", "/").replace("\\", "/").lower()
    return re.sub(r"(?<![\w:./-])/(?:mnt/)?([a-z])/", r"\1:/", t)


def dentro(caminho: str, pasta: str) -> bool:
    """`caminho` é a própria `pasta` ou está dentro dela? (os dois na `forma`; compara pasta por pasta, então
    `EditorImpressao-arquivos` não está dentro de `EditorImpressao`)."""
    c, p = forma(caminho).rstrip("/"), forma(pasta).rstrip("/")
    return c == p or c.startswith(p + "/")


def _limpa(caminho: str) -> str:
    """O caminho sem `.`, `..` e `//` repetidas, sem perder o disco (`d:/..` fica `d:/`)."""
    m = re.match(r"^([a-z]:)(/.*)?$", caminho)
    if m:
        return m.group(1) + posixpath.normpath(m.group(2) or "/").replace("//", "/")
    return posixpath.normpath(caminho)


def _destino(alvo: str | None, atual: str | None, casa: str) -> str | None:
    """A pasta para onde `cd <alvo>` vai, a partir de `atual`; None se não dá para saber (variável, conta, padrão)."""
    if alvo is None:
        return None
    if alvo == "~" or alvo.startswith(("~/", "~\\")):
        alvo = casa + alvo[1:]
    if not alvo or re.search(r"[$`%*?]|^~", alvo):
        return None
    f = forma(alvo)
    if re.match(r"^[a-z]:$", f):
        f += "/"
    if re.match(r"^[a-z]:/", f) or f.startswith("/"):
        return _limpa(f)
    return None if atual is None else _limpa(atual.rstrip("/") + "/" + f)


def _palavras(parte: str) -> list[str]:
    """As palavras de uma parte do comando, sem as aspas (a barra invertida do Windows fica como está, menos `\\ `)."""
    palavras, atual, aspa, tem = [], [], None, False
    i = 0
    while i < len(parte):
        c = parte[i]
        if aspa:
            if c == aspa:
                aspa = None
            else:
                atual.append(c)
        elif c in "\"'":
            aspa, tem = c, True
        elif c == "\\" and i + 1 < len(parte) and parte[i + 1] == " ":
            atual.append(" ")
            tem = True
            i += 1
        elif c.isspace():
            if atual or tem:
                palavras.append("".join(atual))
            atual, tem = [], False
        else:
            atual.append(c)
            tem = True
        i += 1
    if atual or tem:
        palavras.append("".join(atual))
    return palavras


def partes(comando: str) -> list[str]:
    """O comando dividido onde a pasta pode mudar: `&&`, `||`, `;`, `|`, `&`, fim de linha, e `(` `)` como partes
    próprias (subshell). Respeita as aspas, `$(...)`, e pula o texto de um heredoc (`<<FIM`) e de um texto do PowerShell
    (`@'` ... `'@`), que não são comandos."""
    saida, atual, aspa, fundo = [], [], None, 0
    heredocs: list[tuple[str, bool]] = []
    i, n = 0, len(comando)

    def fecha():
        texto = "".join(atual).strip()
        if texto:
            saida.append(texto)
        atual.clear()

    while i < n:
        c = comando[i]
        if aspa:
            atual.append(c)
            if c == aspa:
                aspa = None
            i += 1
            continue
        if c == "@" and comando[i + 1:i + 2] in ("'", '"') and comando[i + 2:i + 3] in ("\n", "\r"):
            fim = comando.find("\n" + comando[i + 1] + "@", i)       # texto do PowerShell: vai até `'@` no começo da linha
            i = n if fim < 0 else fim + 3
            atual.append("TEXTO")
            continue
        if c in "\"'":
            aspa = c
            atual.append(c)
            i += 1
            continue
        if c == "$" and comando[i + 1:i + 2] == "(":
            fundo += 1
            atual.append("$(")
            i += 2
            continue
        if fundo:
            fundo += c == "("
            fundo -= c == ")"
            atual.append(c)
            i += 1
            continue
        if c == "<" and comando[i:i + 2] == "<<" and comando[i + 2:i + 3] != "<":
            m = re.match(r"<<(-?)\s*[\"']?([\w.-]+)[\"']?", comando[i:])
            if m:
                heredocs.append((m.group(2), bool(m.group(1))))
                atual.append(m.group(0))
                i += m.end()
                continue
        if c == "\n":
            fecha()
            i += 1
            while heredocs:                                      # o texto do heredoc não é comando
                fim_da_palavra, recuo = heredocs.pop(0)
                while i < n:
                    j = comando.find("\n", i)
                    linha = comando[i:n if j < 0 else j]
                    i = n if j < 0 else j + 1
                    if (linha.strip() if recuo else linha.rstrip("\r")) == fim_da_palavra:
                        break
            continue
        if c in ";|&":
            fecha()
            i += 2 if comando[i:i + 2] in ("&&", "||") else 1
            continue
        if c in "()":
            fecha()
            saida.append(c)
            i += 1
            continue
        if c == "\\" and i + 1 < n and comando[i + 1] in ";&|()":
            atual.append(comando[i + 1])
            i += 2
            continue
        atual.append(c)
        i += 1
    fecha()
    return saida


def _alvo_do_cd(nome: str, args: list[str]) -> tuple[str | None, bool]:
    """(o alvo, é `cd -`?). Pula as opções (`-P`, `/d`, `-PassThru`); `-Path X` e `-LiteralPath X` dão o X."""
    i = 0
    while i < len(args):
        a = args[i]
        if a == "-":
            return None, True
        if a.lower() in ("-path", "-literalpath"):
            return (args[i + 1] if i + 1 < len(args) else None), False
        if a.lower() == "-stackname":
            i += 2
            continue
        if a.startswith("-") or (a.lower() == "/d" and nome in ("cd", "chdir")):
            i += 1
            continue
        return a, False
    return ("~" if nome in ("cd", "chdir") else None), False


def _programa(palavra: str) -> str:
    """O nome do programa sem a pasta e sem `.exe`, em minúsculas (`C:\\...\\git.exe` → `git`)."""
    return re.split(r"[\\/]", palavra)[-1].lower().removesuffix(".exe")


def pastas_onde_roda(comando: str, cwd: str | None, casa: str | None = None) -> list[str | None]:
    """As pastas (na `forma`) onde roda cada parte do comando que faz alguma coisa (as que só mudam de pasta não
    contam), na ordem. None = não deu para saber (um `cd` para variável ou conta, ou sem o `cwd`)."""
    casa = forma(casa if casa is not None else str(Path.home()))
    return _pastas(comando, forma(cwd) if cwd else None, casa, 0)


def _pastas(comando: str, inicio: str | None, casa: str, fundo: int) -> list[str | None]:
    atual, anterior = inicio, inicio
    pilha_do_pushd: list[str | None] = []
    pilha_do_subshell: list[tuple[str | None, str | None]] = []
    saida: list[str | None] = []
    for parte in partes(comando):
        if parte == "(":
            pilha_do_subshell.append((atual, anterior))
            continue
        if parte == ")":
            if pilha_do_subshell:
                atual, anterior = pilha_do_subshell.pop()
            continue
        palavras = _palavras(parte)
        while palavras and (re.match(r"^[A-Za-z_]\w*=", palavras[0]) or palavras[0] in ("{", "}", "env", "&")):
            palavras.pop(0)                                      # `X=y cmd`, `{ cmd; }`, `env cmd`, `& "git.exe"`
        if not palavras:
            continue
        nome = _programa(palavras[0])
        if nome in MUDAM_A_PASTA:
            alvo, volta = _alvo_do_cd(nome, palavras[1:])
            novo = anterior if volta else _destino(alvo, atual, casa)
            if nome in ("pushd", "push-location"):
                pilha_do_pushd.append(atual)
            anterior, atual = atual, novo
            continue
        if nome in VOLTAM_A_PASTA:
            anterior, atual = atual, (pilha_do_pushd.pop() if pilha_do_pushd else None)
            continue
        interno = _comando_interno(nome, palavras[1:])
        if interno is not None and fundo < 5:
            saida += _pastas(interno, atual, casa, fundo + 1)    # o shell de dentro começa na pasta de agora
            continue
        saida.append(_pasta_do_git(nome, palavras[1:], atual, casa))
    return saida


def _comando_interno(nome: str, args: list[str]) -> str | None:
    """O comando de `bash -c "..."`, `powershell -Command "..."` ou `cmd /c ...`; None se não é um desses."""
    for i, a in enumerate(args):
        baixa = a.lower()
        if nome in SHELLS_COM_C and baixa == "-c" and i + 1 < len(args):
            return args[i + 1]
        if nome in POWERSHELLS and len(baixa) > 1 and "-command".startswith(baixa) and i + 1 < len(args):
            return " ".join(args[i + 1:])
        if nome == "cmd" and baixa in ("/c", "/k") and i + 1 < len(args):
            return " ".join(args[i + 1:])
    return None


def _pasta_do_git(nome: str, args: list[str], atual: str | None, casa: str) -> str | None:
    """A pasta onde roda a parte: a de agora, ou, num `git -C <pasta>`, essa pasta (a partir da de agora)."""
    if nome != "git":
        return atual
    pasta, i = atual, 0
    while i < len(args) - 1:
        if args[i] == "-C":
            pasta = _destino(args[i + 1], pasta, casa)
        elif args[i] != "-c" and not args[i].startswith("-"):
            break                                                # o subcomando: acabaram as opções do git
        i += 2 if args[i] in ("-C", "-c") else 1
    return pasta
