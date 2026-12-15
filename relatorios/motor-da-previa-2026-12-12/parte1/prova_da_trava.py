"""A prova do acerto do teste da trava (D-1062): roda o teste como estava (`61e86dcb`) e o da pasta contra quatro
configuracoes: a de hoje, uma sem os ganchos, uma cujo gancho nao pega a abertura de agente, e o arquivo faltando. As
configuracoes de mentira ficam numa pasta em _tmp/, com uma copia do arquivo de teste ao lado (o teste procura a
configuracao a partir do lugar dele): a configuracao de verdade so e lida.

Uso (da raiz da copia, com o Python do projeto): python relatorios/motor-da-previa-2026-12-12/parte1/prova_da_trava.py
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
ARQUIVO = "tests/test_trava_ganchos_para_ligar.py"
ANTIGO, NOVO = "test_tem_que_barrar_nao_esta_ligada_ainda", "test_a_trava_dos_agentes_esta_ligada"


def configuracoes() -> dict[str, str | None]:
    """O nome de cada caso e o texto da configuracao (None: sem o arquivo)."""
    hoje = (RAIZ / ".claude" / "settings.json").read_text(encoding="utf-8")
    sem, outro = json.loads(hoje), json.loads(hoje)
    sem.pop("hooks")
    for g in outro["hooks"]["PreToolUse"]:
        g["matcher"] = "Edit|Write"
    return {"a de hoje": hoje, "sem os ganchos": json.dumps(sem),
            "o gancho nao pega a abertura de agente": json.dumps(outro), "sem o arquivo": None}


def rodar(fonte: bytes, teste: str, configuracao: str | None) -> str:
    """Roda `teste` do arquivo `fonte` numa pasta nova com esta configuracao: "passa", ou "falha" e o porque."""
    (RAIZ / "_tmp").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=RAIZ / "_tmp", prefix="trava-") as nome:
        pasta = Path(nome)
        (pasta / "tests").mkdir()
        (pasta / ARQUIVO).write_bytes(fonte)
        if configuracao is not None:
            (pasta / ".claude").mkdir()
            (pasta / ".claude" / "settings.json").write_text(configuracao, encoding="utf-8")
        r = subprocess.run([sys.executable, "-m", "pytest", f"{ARQUIVO}::{teste}", "-q", "--tb=line", "-p",
                            "no:cacheprovider", "--rootdir", "."], cwd=pasta, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env={**os.environ, "PYTHONPATH": str(RAIZ), "PYTHONUTF8": "1"})
    if r.returncode == 0:
        return "passa"
    assert r.returncode == 1, r.stdout + r.stderr                 # 1: o teste rodou e falhou; outro: nem rodou
    return "falha: " + next((l.split("AssertionError: ")[1] for l in r.stdout.splitlines() if "AssertionError: " in l), "?")


def main() -> None:
    """Mostra, de cada configuracao, o resultado do teste como estava e do acertado."""
    antigo = subprocess.run(["git", "show", f"61e86dcb:{ARQUIVO}"], cwd=RAIZ, capture_output=True, check=True).stdout
    for nome, texto in configuracoes().items():
        print(f"{nome}\n  como estava: {rodar(antigo, ANTIGO, texto)}\n  acertado: "
              f"{rodar((RAIZ / ARQUIVO).read_bytes(), NOVO, texto)}")


if __name__ == "__main__":
    main()
