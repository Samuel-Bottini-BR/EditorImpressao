"""De qual ordem é cada agente: a trava anota "a ordem X abriu um agente do papel P" e, quando o agente nasce, liga o
`agent_id` à ordem; a espera do agente que não nasceu vence (M2). Pega o E02 (a peça 22 sabe a lista do agente).
Teste: tests/test_trava_comum_agentes.py."""

from __future__ import annotations

import json
import os
import time
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path

from ... import conversa_com_o_git as git

ARQUIVO = "trava-agentes.json"          # no `.git` comum: fora do que vai em commit, e o mesmo para todas as cópias
PRAZO_PARA_NASCER = timedelta(minutes=10)   # o agente nasce em segundos; passado isso, a espera não vale mais
PRAZO_DA_TRANCA = 30                         # segundos: tranca mais velha que isso é de quem caiu no meio


def _arquivo(raiz: Path | str) -> Path:
    return git.pasta_comum_do_git(raiz) / ARQUIVO


@contextmanager
def _trancado(raiz: Path | str):
    """Uma abertura por vez lendo e gravando o arquivo (duas ao mesmo tempo não se atropelam). `TimeoutError` se não
    der para trancar em 10 s."""
    tranca = _arquivo(raiz).with_suffix(".tranca")
    fim = time.monotonic() + 10
    while True:
        try:
            fd = os.open(tranca, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except FileExistsError:
            try:
                if time.time() - tranca.stat().st_mtime > PRAZO_DA_TRANCA:
                    tranca.unlink(missing_ok=True)
                    continue
            except OSError:
                pass
            if time.monotonic() > fim:
                raise TimeoutError("a ligação dos agentes está trancada por outra abertura")
            time.sleep(0.1)
    try:
        yield
    finally:
        os.close(fd)
        tranca.unlink(missing_ok=True)


def _ler(raiz: Path | str) -> dict:
    p = _arquivo(raiz)
    if not p.exists():
        return {"esperando": [], "agentes": {}}
    dados = json.loads(p.read_text(encoding="utf-8"))          # quebrado: ValueError sobe (a trava recusa)
    if not isinstance(dados, dict) or not {"esperando", "agentes"} <= dados.keys():
        raise ValueError(f"o arquivo {p} da trava não está na forma esperada")
    limite = (datetime.now() - PRAZO_PARA_NASCER).isoformat(timespec="seconds")
    dados["esperando"] = [e for e in dados["esperando"] if e.get("quando", "") >= limite]
    return dados


def _gravar(raiz: Path | str, dados: dict) -> None:
    p = _arquivo(raiz)
    temporario = p.with_suffix(".tmp")
    temporario.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(temporario, p)                                  # troca inteira: nunca um arquivo pela metade


def esperando_nascer(raiz: Path | str, papel: str) -> str | None:
    """A ordem que abriu, há menos de 10 minutos, um agente deste papel que ainda não nasceu, ou None."""
    return next((e["ordem"] for e in _ler(raiz)["esperando"] if e["papel"] == papel), None)


def anotar_abertura(raiz: Path | str, ordem: str, papel: str, quando: datetime | None = None) -> None:
    """Anota que a ordem abriu um agente do papel. Recusa (ValueError) se outro do mesmo papel ainda espera nascer."""
    with _trancado(raiz):
        dados = _ler(raiz)
        if any(e["papel"] == papel for e in dados["esperando"]):
            raise ValueError(f"outro agente do papel {papel} ainda não nasceu")
        momento = (quando or datetime.now()).isoformat(timespec="seconds")
        dados["esperando"].append({"ordem": ordem, "papel": papel, "quando": momento})
        _gravar(raiz, dados)


def desfazer_abertura(raiz: Path | str, ordem: str, papel: str) -> None:
    """Tira a anotação (a marca "Aberta" não chegou a ser escrita)."""
    with _trancado(raiz):
        dados = _ler(raiz)
        dados["esperando"] = [e for e in dados["esperando"] if (e["ordem"], e["papel"]) != (ordem, papel)]
        _gravar(raiz, dados)


def ligar_nascimento(raiz: Path | str, agent_id: str, papel: str | None) -> str | None:
    """Liga o agente que nasceu à ordem que abriu o papel dele. Devolve a ordem, ou None se ninguém o esperava (agente
    aberto sem a trava, ou por outro agente)."""
    with _trancado(raiz):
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
