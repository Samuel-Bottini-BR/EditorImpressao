"""Peça 23: no começo da conversa e no nascimento de cada agente, uma linha que prova que a trava está ligada, pelo que
conferiu de verdade (o gancho na configuração e o comando dele barrando um pedido errado de prova; D-956). Não recusa:
avisa. Pega o E11 e o E10. Teste: tests/test_trava_c23_aviso_ao_abrir_a_conversa.py."""

from __future__ import annotations

import json
import subprocess
from datetime import datetime

from ..comum import entrada_do_gancho as eg
from ..comum import ordens_que_contam
from ..comum.recusa import Recusa

NUMERO = 23
MOMENTOS = (eg.COMECO,)
PEDIDO_ERRADO = {"hook_event_name": "PreToolUse", "tool_name": "Agent",
                 "tool_input": {"subagent_type": "implementador", "prompt": "prova da trava: pedido sem ordem"}}


def conferir(ctx) -> list[Recusa]:
    return []                                     # esta peça não barra (o gancho do começo não barra, pela documentação)


def _comandos_de_abrir_agente(texto: str) -> list[str]:
    dados = json.loads(texto)
    saida = []
    for g in (dados.get("hooks") or {}).get("PreToolUse") or []:
        if ordens_que_contam.matcher_pega(g.get("matcher"), "Agent"):
            saida += [h.get("command") for h in g.get("hooks") or [] if h.get("type") == "command" and h.get("command")]
    return saida


def linha(ctx, prazo: float = 120) -> str:
    """A linha para o Samuel e para quem trabalha: "Trava ligada (...)" com o que conferiu, ou "TRAVA DESLIGADA: ..."."""
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    arquivo = ctx.raiz / ordens_que_contam.CONFIGURACAO
    try:
        comandos = _comandos_de_abrir_agente(arquivo.read_text(encoding="utf-8")) if arquivo.is_file() else []
    except (OSError, ValueError) as e:
        return f"TRAVA DESLIGADA ({agora}): a configuração não abre ({e})"
    if not comandos:
        return f"TRAVA DESLIGADA ({agora}): o gancho de abrir agente não está em {ordens_que_contam.CONFIGURACAO}"
    for comando in comandos:
        try:
            r = subprocess.run(comando, shell=True, cwd=str(ctx.raiz), input=json.dumps(PEDIDO_ERRADO),
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=prazo,
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except (OSError, subprocess.TimeoutExpired) as e:
            return f"TRAVA DESLIGADA ({agora}): o comando do gancho não rodou ({type(e).__name__})"
        if r.returncode != 2 or "conferência 1" not in r.stderr:
            return (f"TRAVA DESLIGADA ({agora}): o pedido errado de prova não foi recusado pela conferência 1 "
                    f"(saída {r.returncode})")
    return (f"Trava ligada ({agora}): o gancho de abrir agente está na configuração, e o pedido errado de prova foi "
            "recusado pela conferência 1.")
