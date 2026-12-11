"""Peça 23: no começo da conversa e no nascimento de cada agente, uma linha que diz se a trava está ligada: todos os ganchos
da configuração única na configuração, e o comando de cada um barrando um pedido errado de prova (D-956). Avisa, não
recusa. Pega o E11 e o E10. Teste: tests/test_trava_c23_aviso_ao_abrir_a_conversa.py."""

from __future__ import annotations

import json
import subprocess
from datetime import datetime

from ..comum import comando_do_gancho
from ..comum import entrada_do_gancho as eg
from ..comum import ordens_que_contam
from ..comum.recusa import Recusa

NUMERO = 23
MOMENTOS = (eg.COMECO,)


def pedido_errado(raiz, ferramenta: str) -> dict:
    """Abrir agente sem ordem: a peça 1 tem de recusar."""
    return {"hook_event_name": "PreToolUse", "tool_name": ferramenta,
            "tool_input": {"subagent_type": "implementador", "prompt": "prova da trava: pedido sem ordem"}}


def retomada_de_prova(raiz, ferramenta: str) -> dict:
    """Retomar um agente numa ordem que não existe: a peça 1 tem de recusar."""
    return {"hook_event_name": "PreToolUse", "tool_name": ferramenta,
            "tool_input": {"to": "prova-da-trava", "message": "Ordem de serviço: `relatorios/prova-da-trava/ORDEM.md`"}}


def edicao_de_prova(raiz, ferramenta: str = "Edit") -> dict:
    """Uma edição de um agente que nenhuma ordem abriu: a peça 22 tem de recusar."""
    return {"hook_event_name": "PreToolUse", "tool_name": ferramenta, "agent_id": "prova-da-trava-sem-ligacao",
            "agent_type": "implementador", "tool_input": {"file_path": str(raiz / "prova-da-trava.txt")}}


def comando_de_prova(raiz, ferramenta: str) -> dict:
    """Um agente mandando trabalho para o ramo único: a peça 29 tem de recusar."""
    return {"hook_event_name": "PreToolUse", "tool_name": ferramenta, "agent_id": "prova-da-trava-sem-ligacao",
            "agent_type": "implementador",
            "tool_input": {"command": f"git push origin HEAD:{ordens_que_contam.RAMO_UNICO}"}}


def gravacao_de_prova(raiz, ferramenta: str) -> dict:
    """Uma aba da Conferência gravada sem dizer qual relatório resume: a peça 20 tem de recusar."""
    return {"hook_event_name": "PreToolUse", "tool_name": ferramenta,
            "tool_input": {"slug": eg.PAGINAS_DA_CENTRAL[0], "path": "conferencias/prova-da-trava", "data": {}}}


# Cada família de ferramentas que a trava confere, o pedido de prova e a peça que tem de recusá-lo. Toda ferramenta do
# `matcher` da configuração única está numa família (o teste confere): ferramenta nova sem prova não passa calada.
PROVAS = [(eg.FERRAMENTAS_DE_ABRIR_AGENTE, pedido_errado, 1), (eg.FERRAMENTAS_DE_RETOMAR, retomada_de_prova, 1),
          (eg.FERRAMENTAS_DE_EDITAR, edicao_de_prova, 22), (eg.FERRAMENTAS_DE_COMANDO, comando_de_prova, 29),
          (eg.FERRAMENTAS_DA_CENTRAL, gravacao_de_prova, 20)]


def conferir(ctx) -> list[Recusa]:
    return []                                     # esta peça não barra (o gancho do começo não barra, pela documentação)


def comandos(dados: dict, evento: str, ferramenta: str | None) -> list[str]:
    """Os comandos da configuração `dados` que rodam no `evento` para a `ferramenta` (None: o evento sem ferramenta, que
    precisa de um grupo que pegue tudo: sem `matcher`, "" ou "*")."""
    saida = []
    for g in (dados.get("hooks") or {}).get(evento) or []:
        if not isinstance(g, dict):
            continue
        pega = (g.get("matcher") in (None, "", "*")) if ferramenta is None else ordens_que_contam.matcher_pega(
            g.get("matcher"), ferramenta)
        if pega:
            saida += [h.get("command") for h in g.get("hooks") or [] if isinstance(h, dict)
                      and h.get("type") == "command" and h.get("command")]
    return saida


def ganchos_que_faltam(dados: dict) -> list[str]:
    """Os ganchos da configuração única (`comando_do_gancho.configuracao()`) que `dados` não tem: cada evento, e cada
    ferramenta do `matcher` (M3: o de editar faltando, ou um `matcher` com Edit e sem Write, é trava desligada)."""
    faltam = []
    for evento, grupos in comando_do_gancho.configuracao()["hooks"].items():
        for grupo in grupos:
            ferramentas = grupo["matcher"].split("|") if grupo.get("matcher") else [None]
            faltam += [f"{evento} {f}" if f else evento for f in ferramentas if not comandos(dados, evento, f)]
    return faltam


def _prova(comando, raiz, entrada, peca, prazo) -> str | None:
    """None se o comando barrou a entrada pela peça esperada; senão o que deu errado."""
    try:
        r = comando_do_gancho.rodar(comando, raiz, json.dumps(entrada), prazo)
    except (OSError, subprocess.TimeoutExpired) as e:
        return f"o comando do gancho não rodou ({type(e).__name__}: {e})"
    if r.returncode != 2 or f"conferência {peca}" not in r.stderr:
        return f"o pedido de prova de {entrada['tool_name']} não foi recusado pela conferência {peca} (saída {r.returncode})"
    return None


def linha(ctx, prazo: float = 120) -> str:
    """"Trava ligada (...)" com o que conferiu, ou "TRAVA DESLIGADA: ..." com o que falhou."""
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    arquivo = ctx.raiz / ordens_que_contam.CONFIGURACAO
    try:
        dados = json.loads(arquivo.read_text(encoding="utf-8")) if arquivo.is_file() else {}
    except (OSError, ValueError) as e:
        return f"TRAVA DESLIGADA ({agora}): a configuração não abre ({e})"
    if not isinstance(dados, dict):
        return f"TRAVA DESLIGADA ({agora}): a configuração não é um objeto JSON"
    faltam = ganchos_que_faltam(dados)
    if faltam:
        return (f"TRAVA DESLIGADA ({agora}): faltam em {ordens_que_contam.CONFIGURACAO} os ganchos de "
                f"{', '.join(faltam[:6])}" + (" e outros" if len(faltam) > 6 else ""))
    provadas = []
    for familia, montar, peca in PROVAS:
        feitos: set[str] = set()
        for ferramenta in familia:
            for comando in comandos(dados, "PreToolUse", ferramenta):
                if comando in feitos:
                    continue
                feitos.add(comando)
                falha = _prova(comando, ctx.raiz, montar(ctx.raiz, ferramenta), peca, prazo)
                if falha:
                    return f"TRAVA DESLIGADA ({agora}): {falha}"
        provadas.append(f"conferência {peca}")
    return (f"Trava ligada ({agora}): todos os ganchos estão na configuração, e os pedidos errados de prova foram "
            f"recusados ({', '.join(provadas)}).")
