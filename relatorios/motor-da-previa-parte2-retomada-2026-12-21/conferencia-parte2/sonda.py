"""Conferencia da segunda parte da previa (verificador, 22/12/2026), item 4: uma sonda.

Poe um teste-sonda (um arquivo .py de teste, escrito no rascunho) na copia `novo` do rascunho
(fora do projeto), roda ele sozinho sem defeito e depois com um defeito posto, e tira tudo no fim
(a sonda sai da copia; o arquivo mexido volta como estava). Nada do projeto e mexido: so a saida.

Uso: python sonda.py <rascunho> <arquivo da sonda> <saida.txt> <arquivo do programa> <trecho de antes> <trecho de depois>
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

RASCUNHO, SONDA, SAIDA = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
ARQ, ANTES, DEPOIS = sys.argv[4], sys.argv[5], sys.argv[6]
PY = r"D:\programas\EditorImpressao\.venv\Scripts\python.exe"
raiz = RASCUNHO / "novo"
destino = raiz / "tests" / ("test_" + SONDA.stem + "_verificador.py")
mexido = raiz / ARQ
guardado = mexido.read_text(encoding="utf-8")
amb = dict(os.environ, QT_QPA_PLATFORM="offscreen", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")


def rodar(titulo: str) -> str:
    r = subprocess.run([PY, "-m", "pytest", str(destino.relative_to(raiz)), "-q", "-s", "-p", "no:cacheprovider",
                        "--tb=short"], cwd=raiz, env=amb, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=1200)
    linhas = [l[:250] for l in (r.stdout + r.stderr).splitlines()
              if any(c in l for c in ("SONDA", "passed", "failed", "Error", "E   "))]
    return f"=== {titulo}\n" + "\n".join(linhas) + "\n"


try:
    shutil.copyfile(SONDA, destino)
    saida = rodar("a sonda, sem defeito")
    assert guardado.count(ANTES) == 1, f"o trecho aparece {guardado.count(ANTES)} vezes"
    mexido.write_text(guardado.replace(ANTES, DEPOIS), encoding="utf-8")
    saida += rodar(f"a sonda, com o defeito ({ARQ}: {DEPOIS.strip()[:160]})")
finally:
    mexido.write_text(guardado, encoding="utf-8")
    destino.unlink(missing_ok=True)
SAIDA.write_text(saida, encoding="utf-8")
print(saida)
