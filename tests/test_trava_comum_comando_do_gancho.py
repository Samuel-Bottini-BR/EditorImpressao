"""O comando do gancho (conferência da trava, G2 e G4): rodado como o Claude Code roda (Git Bash, CLAUDE_PROJECT_DIR),
toda falha vira a saída 2, que barra; e o arquivo que liga a trava é gerado do lugar único."""

import json
from pathlib import Path

import pytest

from regras_dos_agentes.trava.comum import comando_do_gancho as cg

RAIZ_DO_CODIGO = Path(__file__).resolve().parents[1]
PEDIDO = json.dumps({"hook_event_name": "PreToolUse", "tool_name": "Agent",
                     "tool_input": {"subagent_type": "implementador", "prompt": "sem ordem"}})


def test_tem_que_barrar_sem_python_e_com_o_modulo_que_nao_abre(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    r = cg.rodar(cg.COMANDO, tmp_path, PEDIDO)                       # a pasta não tem o .venv: sem Python
    assert r.returncode == 2 and "Python" in r.stderr
    import venv
    venv.create(tmp_path / ".venv", with_pip=False)                  # um Python de verdade, sem o projeto ao alcance
    monkeypatch.delenv("PYTHONPATH", raising=False)
    r = cg.rodar(cg.COMANDO, tmp_path, PEDIDO)
    assert r.returncode == 2                                         # o módulo não abre: era saída 1, e passava


def test_nao_pode_barrar_o_arquivo_que_liga_e_o_gerado_daqui():
    arquivo = RAIZ_DO_CODIGO / "regras_dos_agentes" / "trava" / "ganchos-para-ligar.json"
    assert arquivo.read_text(encoding="utf-8") == cg.texto_da_configuracao()
    assert cg.bash_do_git() and "System32" not in cg.bash_do_git()   # nunca o bash do WSL


def test_tem_que_barrar_n6_sem_o_git_no_path_nunca_o_bash_do_path(tmp_path, monkeypatch):
    """Conferência da volta 2 da trava, N6 (08/12/2026): sem o git no PATH, `bash_do_git` devolvia o `bash` do PATH, que
    no Windows pode ser o do WSL. Peça de mentira: um `bash.exe` vazio numa pasta, no lugar do bash do WSL (só a lógica
    de achar; o Git Bash de verdade é provado no teste acima)."""
    (tmp_path / "bash.exe").write_bytes(b"")
    monkeypatch.setenv("PATH", str(tmp_path))
    assert cg.bash_do_git() is None, f"sem o git, achou outro bash: {cg.bash_do_git()}"
