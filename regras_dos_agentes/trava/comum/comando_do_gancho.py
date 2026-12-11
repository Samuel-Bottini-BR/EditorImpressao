"""O comando do gancho e o jeito único de rodá-lo como o Claude Code roda (no Git Bash, na pasta do projeto, com
CLAUDE_PROJECT_DIR). Pega o E10: falha que vira "passou". Teste: tests/test_trava_comum_comando_do_gancho.py."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

from . import entrada_do_gancho as eg

# Qualquer saída diferente de 0 vira 2 (a que barra): Python ausente, módulo quebrado, pasta que não abre. Na cópia de
# trabalho, o Python é o da pasta principal (o `.venv` só existe lá). Escrito uma vez aqui; o `ganchos-para-ligar.json`
# é gerado daqui (o teste confere que os dois são iguais).
COMANDO = (
    'd="$CLAUDE_PROJECT_DIR"; cd "$d" || { echo "Trava: a pasta do projeto nao abre; o pedido foi barrado." >&2; '
    'exit 2; }; c="$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null)"; p=""; '
    'for x in "$d/.venv/Scripts/python.exe" "${c%/.git}/.venv/Scripts/python.exe"; do '
    'if [ -f "$x" ]; then p="$x"; break; fi; done; '
    'if [ -z "$p" ]; then echo "Trava: nao achei o Python do projeto; nada foi conferido e o pedido foi barrado." >&2; '
    'exit 2; fi; PYTHONUTF8=1 "$p" -m regras_dos_agentes.trava gancho; r=$?; [ "$r" -eq 0 ] || exit 2'
)
# As ferramentas que o gancho pega: as listas de `entrada_do_gancho` (o lugar único), juntas.
MATCHER = "|".join(eg.FERRAMENTAS_CONFERIDAS)


def configuracao() -> dict:
    """Os ganchos que ligam a trava (o conteúdo do `ganchos-para-ligar.json`)."""
    gancho = [{"type": "command", "command": COMANDO, "timeout": 120}]
    return {"hooks": {"PreToolUse": [{"matcher": MATCHER, "hooks": gancho}],
                      "PostToolUse": [{"matcher": "|".join(eg.FERRAMENTAS_DE_LER), "hooks": gancho}],
                      "SessionStart": [{"hooks": [dict(gancho[0], timeout=180)]}],
                      "SubagentStart": [{"hooks": [dict(gancho[0], timeout=180)]}]}}


def texto_da_configuracao() -> str:
    return json.dumps(configuracao(), ensure_ascii=False, indent=2) + "\n"


def bash_do_git() -> str | None:
    """O Git Bash (o shell que o Claude Code usa no Windows), achado só pela pasta do git; None sem ele. Nunca o `bash`
    do PATH: no Windows ele pode ser o do WSL (conferência da trava, N6), e aí a 23 diz "desligada" (o lado seguro)."""
    git = shutil.which("git")
    for pasta in Path(git).resolve().parents if git else []:
        candidato = pasta / "bin" / "bash.exe"
        if candidato.is_file():
            return str(candidato)
    return None


def rodar(comando: str, raiz: Path | str, entrada: str, prazo: float = 120) -> subprocess.CompletedProcess:
    """Roda `comando` como o Claude Code roda um gancho. `OSError` se não há Git Bash; `TimeoutExpired` sobe."""
    bash = bash_do_git()
    if bash is None:
        raise OSError("não achei o Git Bash")
    ambiente = dict(os.environ, CLAUDE_PROJECT_DIR=str(raiz))
    return subprocess.run([bash, "-c", comando], cwd=str(raiz), input=entrada, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=prazo, env=ambiente,
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
