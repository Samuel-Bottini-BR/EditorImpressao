"""De qual ordem é cada agente: a trava anota "a ordem X abriu um agente do papel P" e, quando o agente nasce, liga o
`agent_id` à ordem. Pega o E02 (a peça 22 sabe a lista do agente). Teste: tests/test_trava_comum_agentes.py."""

from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path

from ... import conversa_com_o_git as git

ARQUIVO = "trava-agentes.json"          # no `.git` comum: fora do que vai em commit, e o mesmo para todas as cópias


def _arquivo(raiz: Path | str) -> Path:
    return git.pasta_comum_do_git(raiz) / ARQUIVO


def _ler(raiz: Path | str) -> dict:
    p = _arquivo(raiz)
    if not p.exists():
        return {"esperando": [], "agentes": {}}
    dados = json.loads(p.read_text(encoding="utf-8"))          # quebrado: ValueError sobe (a trava recusa)
    if not isinstance(dados, dict) or not {"esperando", "agentes"} <= dados.keys():
        raise ValueError(f"o arquivo {p} da trava não está na forma esperada")
    return dados


def _gravar(raiz: Path | str, dados: dict) -> None:
    p = _arquivo(raiz)
    temporario = p.with_suffix(".tmp")
    temporario.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(temporario, p)                                  # troca inteira: nunca um arquivo pela metade


def esperando_nascer(raiz: Path | str, papel: str) -> str | None:
    """A ordem que abriu um agente deste papel que ainda não nasceu, ou None."""
    return next((e["ordem"] for e in _ler(raiz)["esperando"] if e["papel"] == papel), None)


def anotar_abertura(raiz: Path | str, ordem: str, papel: str) -> None:
    """Anota que a ordem abriu um agente do papel. Quem chama confere antes `esperando_nascer` (duas aberturas do mesmo
    papel ao mesmo tempo deixariam a ligação em dúvida: a segunda é recusada até a primeira nascer)."""
    dados = _ler(raiz)
    dados["esperando"].append({"ordem": ordem, "papel": papel, "quando": datetime.now().isoformat(timespec="seconds")})
    _gravar(raiz, dados)


def ligar_nascimento(raiz: Path | str, agent_id: str, papel: str | None) -> str | None:
    """Liga o agente que nasceu à ordem que abriu o papel dele (a primeira que espera). Devolve a ordem, ou None se
    ninguém o esperava (agente aberto sem a trava, ou por outro agente)."""
    dados = _ler(raiz)
    i = next((k for k, e in enumerate(dados["esperando"]) if e["papel"] == papel), None)
    if i is None:
        return None
    ordem = dados["esperando"].pop(i)["ordem"]
    dados["agentes"][agent_id] = ordem
    _gravar(raiz, dados)
    return ordem


def ordem_do_agente(raiz: Path | str, agent_id: str) -> str | None:
    """A ordem do agente, ou None se ele não tem ligação."""
    return _ler(raiz)["agentes"].get(agent_id)
