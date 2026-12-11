"""O que o Claude Code manda ao gancho: em que momento estamos, o pedido de abrir agente, o arquivo editado, a gravação
na Central, e as ordens que o pedido cita. Pega o E10 (o que não se lê não passa). Teste:
tests/test_trava_comum_entrada_do_gancho.py."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

# Os momentos em que as peças rodam (cada peça declara os seus). Os quatro primeiros vêm do Claude Code; os outros, dos
# comandos da trava que a gerente roda.
ABRIR_AGENTE = "abrir agente"
EDITAR = "editar arquivo"
GRAVAR_NA_CENTRAL = "gravar na Central"
COMECO = "começo da conversa ou nascimento de agente"
PODE = "marcar o pode"
ENTREGAR = "entregar"
FECHAR_OU_PARAR = "fechar ou parar"
COMANDO = "rodar comando"
LEITURA = "arquivo lido"
MOMENTOS = (ABRIR_AGENTE, EDITAR, GRAVAR_NA_CENTRAL, COMECO, PODE, ENTREGAR, FECHAR_OU_PARAR, COMANDO, LEITURA)
# A leitura de um arquivo, depois de lida (PostToolUse do Read; documentação dos ganchos: `tool_input.file_path`
# absoluto): a trava anota a imagem que o agente abriu (D-1003, peça 31).
FERRAMENTAS_DE_LER = ("Read",)

FERRAMENTAS_DE_ABRIR_AGENTE = ("Task", "Agent", "Workflow")
# Retomar um agente que já trabalhou (documentação dos agentes, "Resume subagents": `SendMessage` com o `to`); com uma
# linha "Ordem de serviço:", é abrir esse agente numa ordem nova (a volta 1, D-1001); sem ela, é recado e passa.
FERRAMENTAS_DE_RETOMAR = ("SendMessage",)
FERRAMENTAS_DE_EDITAR = ("Edit", "Write", "NotebookEdit", "MultiEdit")
# Os comandos (documentação dos ganchos: "Match `Bash|PowerShell` in hooks that inspect shell commands").
FERRAMENTAS_DE_COMANDO = ("Bash", "PowerShell")
# A Central (CLAUDE.md §10.10): a ferramenta antiga e as de hoje, e os dois nomes da página.
FERRAMENTAS_DA_CENTRAL = ("ArtifactData", "mcp__claude-artifacts__db_write", "mcp__claude-artifacts__db_str_replace")
PAGINAS_DA_CENTRAL = ("XNFrsdVR7q4K8cBcxNftZy", "f5e9efcb-3ac3-4e35-845a-ea51f84f7c04")
# Todas as ferramentas que a trava confere (o `matcher` do gancho é feito daqui; a peça 23 prova cada família).
FERRAMENTAS_CONFERIDAS = (FERRAMENTAS_DE_ABRIR_AGENTE + FERRAMENTAS_DE_RETOMAR + FERRAMENTAS_DE_EDITAR
                          + FERRAMENTAS_DE_COMANDO + FERRAMENTAS_DA_CENTRAL)


class EntradaIlegivel(ValueError):
    """O que o Claude Code mandou não deu para ler: a trava recusa (nunca "passou")."""


@dataclass
class Entrada:
    """A entrada do gancho lida. `momento` None = nada que a trava confira (o gancho deixa passar)."""

    momento: str | None
    ferramenta: str = ""
    papel: str | None = None
    modelo: str | None = None
    esforco: str | None = None
    texto: str = ""                                # o pedido ao agente (o prompt), o Workflow inteiro, ou o comando
    arquivo: str | None = None                     # o arquivo que a ferramenta de editar vai mudar
    agent_id: str | None = None                    # presente quando quem chama é um agente (documentação dos ganchos)
    agent_type: str | None = None
    retomado: str | None = None                    # o agente que o SendMessage retoma (o `to`), na volta 1 (D-1001)
    cwd: str | None = None                         # a pasta de quem chama, no comando (documentação dos ganchos: `cwd`)
    dados: dict = field(default_factory=dict)      # o tool_input inteiro


def ler(entrada_json: str) -> Entrada:
    """Lê o JSON do gancho (documentação dos ganchos do Claude Code: `hook_event_name`, `tool_name`, `tool_input`,
    `agent_id`, `agent_type`, e, no comando, `cwd`). `EntradaIlegivel` se não for JSON, ou se faltar o que aquele
    momento precisa. O `cwd` que falta fica None (a peça 29 confere então só o texto do comando, como antes da volta 4:
    a documentação diz que o Claude Code sempre o manda; ressalva da volta 4)."""
    try:
        e = json.loads(entrada_json)
    except (TypeError, ValueError) as erro:
        raise EntradaIlegivel(f"a entrada do gancho não é JSON ({erro})") from erro
    if not isinstance(e, dict):
        raise EntradaIlegivel("a entrada do gancho não é um objeto JSON")
    evento = e.get("hook_event_name")
    agente = {"agent_id": e.get("agent_id"), "agent_type": e.get("agent_type")}
    if evento == "PostToolUse":
        dados = e.get("tool_input")
        if e.get("tool_name") not in FERRAMENTAS_DE_LER:
            return Entrada(None, ferramenta=e.get("tool_name") or "", **agente)
        arquivo = dados.get("file_path") if isinstance(dados, dict) else None
        if not isinstance(arquivo, str) or not arquivo.strip():
            raise EntradaIlegivel("a leitura veio sem o caminho do arquivo")
        return Entrada(LEITURA, e["tool_name"], arquivo=arquivo, dados=dados, **agente)
    if evento in ("SessionStart", "SubagentStart"):
        return Entrada(COMECO, ferramenta=evento, **agente)
    ferramenta = e.get("tool_name") or ""
    dados = e.get("tool_input")
    if ferramenta in FERRAMENTAS_CONFERIDAS:
        if not isinstance(dados, dict):
            raise EntradaIlegivel(f"o pedido de {ferramenta} veio sem tool_input")
    else:
        return Entrada(None, ferramenta=ferramenta, **agente)
    if ferramenta in FERRAMENTAS_DE_COMANDO:
        comando = dados.get("command")
        if not isinstance(comando, str):
            raise EntradaIlegivel(f"o pedido de {ferramenta} veio sem o comando")
        cwd = e.get("cwd")                         # "Current working directory when the hook is invoked" (D-991, volta 4)
        if cwd is not None and (not isinstance(cwd, str) or not cwd.strip()):
            raise EntradaIlegivel(f"o pedido de {ferramenta} veio com a pasta (cwd) que não se lê")
        return Entrada(COMANDO, ferramenta, texto=comando, dados=dados, cwd=cwd, **agente)
    if ferramenta in FERRAMENTAS_DE_RETOMAR:
        texto = json.dumps(dados, ensure_ascii=False).replace("\\n", "\n")
        if not any(LINHA_DA_ORDEM.search(l) for l in texto.splitlines()):
            return Entrada(None, ferramenta=ferramenta, dados=dados, **agente)        # recado: não abre nada
        return Entrada(ABRIR_AGENTE, ferramenta, texto=texto, dados=dados, retomado=str(dados.get("to") or ""),
                       **agente)
    if ferramenta == "Workflow":
        texto = json.dumps(dados, ensure_ascii=False)
        script = dados.get("scriptPath")
        if script and Path(script).is_file():
            texto += "\n" + Path(script).read_text(encoding="utf-8", errors="replace")
        return Entrada(ABRIR_AGENTE, ferramenta, texto=texto.replace("\\n", "\n"), dados=dados, **agente)
    if ferramenta in FERRAMENTAS_DE_ABRIR_AGENTE:
        return Entrada(ABRIR_AGENTE, ferramenta, papel=(dados.get("subagent_type") or "").strip() or None,
                       modelo=dados.get("model"), esforco=dados.get("effort"), texto=dados.get("prompt") or "",
                       dados=dados, **agente)
    if ferramenta in FERRAMENTAS_DE_EDITAR:
        arquivo = dados.get("file_path") or dados.get("notebook_path")
        if not isinstance(arquivo, str) or not arquivo.strip():
            raise EntradaIlegivel(f"o pedido de {ferramenta} veio sem o caminho do arquivo")
        return Entrada(EDITAR, ferramenta, arquivo=arquivo, dados=dados, **agente)
    pagina = dados.get("slug") or dados.get("artifact") or dados.get("id") or ""
    if not any(p in str(pagina) for p in PAGINAS_DA_CENTRAL):
        return Entrada(None, ferramenta=ferramenta, dados=dados, **agente)
    return Entrada(GRAVAR_NA_CENTRAL, ferramenta, dados=dados, **agente)


@dataclass
class Gravacao:
    """Uma gravação na Central: o documento, os dados quando ela troca o documento inteiro, ou o texto do pedaço."""

    caminho: str
    inteira: dict | None = None
    pedaco: str | None = None
    problema: str | None = None


CAMINHO_DA_CENTRAL = re.compile(r"^[^/\s]+(?:/[^/\s]+)+$")       # "coleção/documento" (e subcoleções)


def caminho_lido(op: dict) -> str | None:
    """O caminho "coleção/documento" de uma gravação (`path`, sem as barras das pontas; ou `collection` com `doc_id` ou
    `id`), ou None se ele falta ou não se lê (conferência da trava, N4: "/conferencias/aba" e `collection` sem o
    documento passavam sem conferir)."""
    if op.get("path") is not None:
        bruto = str(op.get("path")).strip().strip("/")
    else:
        doc = op.get("doc_id") or op.get("id")
        bruto = f"{op['collection']}/{doc}" if op.get("collection") and doc else ""
    return bruto if CAMINHO_DA_CENTRAL.match(bruto) else None


def _uma_gravacao(op: dict, acao_padrao: str) -> Gravacao | None:
    """Uma gravação lida de um pedido (ou de um item do lote); None se ela apaga."""
    acao = (op.get("op") or op.get("action") or acao_padrao or "").lower()
    if acao == "delete":
        return None
    caminho = caminho_lido(op)
    if caminho is None:
        return Gravacao("", problema=f"caminho vazio ou que não se lê: {json.dumps(op, ensure_ascii=False)[:80]}")
    if acao not in ("set", "write"):
        return Gravacao(caminho, pedaco=json.dumps(op, ensure_ascii=False))
    if isinstance(op.get("data"), dict):
        return Gravacao(caminho, inteira=op["data"])
    arquivo = op.get("file_path")
    try:
        dados = json.loads(Path(arquivo).read_text(encoding="utf-8")) if arquivo else None
    except (OSError, ValueError) as e:
        return Gravacao(caminho, problema=f"não deu para ler o arquivo da gravação ({e})")
    return Gravacao(caminho, inteira=dados if isinstance(dados, dict) else None,
                    problema=None if isinstance(dados, dict) else "a gravação não traz os dados do documento")


def gravacoes_na_central(dados: dict, ferramenta: str) -> list[Gravacao]:
    """Todas as gravações de um pedido à Central, nos jeitos que existem: o lote (`ops`, das ferramentas de hoje e do
    `batch` antigo, com `data` ou `file_path`), a gravação de um documento (`path` ou `collection`+`doc_id`) e o pedaço
    (`str_replace`, `merge`, `update`). Conferência da trava, G3."""
    if isinstance(dados.get("ops"), list):
        saida = [_uma_gravacao(op, "set") for op in dados["ops"] if isinstance(op, dict)]
    else:
        padrao = "str_replace" if ferramenta.endswith("str_replace") else ("set" if "data" in dados else "")
        saida = [_uma_gravacao(dados, padrao)]
    return [g for g in saida if g is not None]


LINHA_DA_ORDEM = re.compile(r"ordem de servi[çc]o\**\s*:\s*\**\s*(?:`([^`]+)`|([^\s\"'`{}]+))", re.I)


def ordens_citadas(texto: str, pasta_do_projeto: Path) -> list[Path]:
    """Os arquivos que o pedido cita em linhas "Ordem de serviço: <caminho>", sem repetir (relativo = da pasta do
    projeto). Quantas e quais valem, quem diz é a peça 1."""
    achados = []
    for linha in texto.splitlines():
        m = LINHA_DA_ORDEM.search(linha)
        if m:
            p = Path((m.group(1) or m.group(2)).strip("\"'.,;"))
            achados.append((p if p.is_absolute() else Path(pasta_do_projeto) / p).resolve())
    return sorted(set(achados))
