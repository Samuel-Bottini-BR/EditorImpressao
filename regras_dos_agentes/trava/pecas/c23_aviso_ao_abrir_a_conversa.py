"""Peça 23: no começo da conversa e no nascimento de cada agente, uma linha que prova que a trava está ligada, pelo que
conferiu de verdade: os ganchos na configuração e o comando deles, rodado como o Claude Code roda, barrando um pedido
errado e uma edição de prova (D-956). Não recusa: avisa. Pega o E11 e o E10. Teste: tests/test_trava_c23_aviso_ao_abrir_a_conversa.py."""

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
PEDIDO_ERRADO = {"hook_event_name": "PreToolUse", "tool_name": "Agent",
                 "tool_input": {"subagent_type": "implementador", "prompt": "prova da trava: pedido sem ordem"}}


def edicao_de_prova(raiz) -> dict:
    """Uma edição de um agente que nenhuma ordem abriu: a peça 22 tem de recusar."""
    return {"hook_event_name": "PreToolUse", "tool_name": "Edit", "agent_id": "prova-da-trava-sem-ligacao",
            "agent_type": "implementador", "tool_input": {"file_path": str(raiz / "prova-da-trava.txt")}}


def conferir(ctx) -> list[Recusa]:
    return []                                     # esta peça não barra (o gancho do começo não barra, pela documentação)


def _comandos(dados: dict, ferramenta: str) -> list[str]:
    saida = []
    for g in (dados.get("hooks") or {}).get("PreToolUse") or []:
        if ordens_que_contam.matcher_pega(g.get("matcher"), ferramenta):
            saida += [h.get("command") for h in g.get("hooks") or [] if h.get("type") == "command" and h.get("command")]
    return saida


def _prova(comando, raiz, entrada, peca, prazo) -> str | None:
    """None se o comando barrou a entrada pela peça esperada; senão o que deu errado."""
    try:
        r = comando_do_gancho.rodar(comando, raiz, json.dumps(entrada), prazo)
    except (OSError, subprocess.TimeoutExpired) as e:
        return f"o comando do gancho não rodou ({type(e).__name__}: {e})"
    if r.returncode != 2 or f"conferência {peca}" not in r.stderr:
        return f"o pedido de prova não foi recusado pela conferência {peca} (saída {r.returncode})"
    return None


def linha(ctx, prazo: float = 120) -> str:
    """"Trava ligada (...)" com o que conferiu, ou "TRAVA DESLIGADA: ..." com o que falhou."""
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    arquivo = ctx.raiz / ordens_que_contam.CONFIGURACAO
    try:
        dados = json.loads(arquivo.read_text(encoding="utf-8")) if arquivo.is_file() else {}
    except (OSError, ValueError) as e:
        return f"TRAVA DESLIGADA ({agora}): a configuração não abre ({e})"
    abrir, editar = _comandos(dados, "Agent"), _comandos(dados, "Edit")
    if not abrir:
        return f"TRAVA DESLIGADA ({agora}): o gancho de abrir agente não está em {ordens_que_contam.CONFIGURACAO}"
    for comando in abrir:
        falha = _prova(comando, ctx.raiz, PEDIDO_ERRADO, 1, prazo)
        if falha:
            return f"TRAVA DESLIGADA ({agora}): {falha}"
    for comando in editar:
        falha = _prova(comando, ctx.raiz, edicao_de_prova(ctx.raiz), 22, prazo)
        if falha:
            return f"TRAVA DESLIGADA ({agora}): na edição, {falha}"
    extra = (" e a edição de prova foi recusada pela conferência 22" if editar
             else "; o gancho de editar não está ligado")
    return (f"Trava ligada ({agora}): o gancho de abrir agente está na configuração, e o pedido errado de prova foi "
            f"recusado pela conferência 1{extra}.")
