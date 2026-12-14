"""A prova do acerto do teste do Mover (D-1062): roda tests/test_decisoes_mover.py::
test_kaique_folha_do_tamanho_do_corte_arrastar_chega_ao_pdf com o desenho da pagina atrasado de proposito, como numa
maquina lenta. Como o teste estava, ele falha (arrasta antes de a pagina cortada chegar); acertado, passa.

Uso (da raiz da copia, com o Python do projeto):
    python relatorios/motor-da-previa-2026-12-12/parte1/atraso_do_mover.py [--atraso 1.5] [--vezes 1] [--do-commit 61e86dcb]

--atraso: quantos segundos cada desenho demora a mais (0: sem atraso). --vezes: quantas vezes seguidas, cada uma num
processo novo. --do-commit: o arquivo de teste como estava naquele commit (posto em _tmp/); sem isto, o da pasta. O
programa e sempre o da pasta. Tudo roda escondido e com a pasta de dados de mentira (tests/conftest.py).
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
ARQUIVO = "tests/test_decisoes_mover.py"
TESTE = "test_kaique_folha_do_tamanho_do_corte_arrastar_chega_ao_pdf"


class Atraso:
    """Ajuda do pytest: cada desenho da pagina demora `segundos` a mais."""

    def __init__(self, segundos: float) -> None:
        """Guarda quanto atrasar."""
        self.segundos = segundos

    def pytest_collection_finish(self) -> None:
        """Com o arquivo de teste ja lido, troca o desenho que a tela usa por um que espera antes de desenhar."""
        import ui.tarefas as tarefas

        fazer = tarefas.renderizar_pagina

        def demorado(*a, **k):
            time.sleep(self.segundos)
            return fazer(*a, **k)
        tarefas.renderizar_pagina = demorado


def _o_arquivo(commit: str) -> tuple[Path, list[str]]:
    """O arquivo de teste a rodar e o que o pytest precisa a mais. O do commit fica fora de `tests/`: a configuracao
    comum dos testes (tests/conftest.py) vai junto, pelo nome."""
    if not commit:
        return RAIZ / ARQUIVO, []
    antigo = RAIZ / "_tmp" / f"mover-{commit}" / Path(ARQUIVO).name
    antigo.parent.mkdir(parents=True, exist_ok=True)
    antigo.write_bytes(subprocess.run(["git", "show", f"{commit}:{ARQUIVO}"], cwd=RAIZ, capture_output=True,
                                      check=True).stdout)
    return antigo, ["-p", "tests.conftest"]


def main() -> int:
    """Roda o teste quantas vezes pedirem, cada uma num processo novo, e conta as que passaram."""
    p = argparse.ArgumentParser()
    p.add_argument("--atraso", type=float, default=1.5)
    p.add_argument("--vezes", type=int, default=1)
    p.add_argument("--do-commit", default="")
    p.add_argument("--uma", action="store_true", help="(uso interno: uma vez, neste processo)")
    a = p.parse_args()
    if a.uma:
        import pytest

        sys.path.insert(0, str(RAIZ))
        arquivo, a_mais = _o_arquivo(a.do_commit)
        return int(pytest.main([f"{arquivo}::{TESTE}", "-q", "--tb=short", "-p", "no:cacheprovider", *a_mais],
                               plugins=[Atraso(a.atraso)]))
    passou = 0
    for n in range(1, a.vezes + 1):
        r = subprocess.run([sys.executable, __file__, "--uma", "--atraso", str(a.atraso), "--do-commit", a.do_commit],
                           cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
        passou += r.returncode == 0
        print(f"vez {n}: {'passou' if r.returncode == 0 else 'FALHOU'}", flush=True)
        if r.returncode:
            print(r.stdout[-2500:] + r.stderr[-1500:], flush=True)
    print(f"o teste {'do commit ' + a.do_commit if a.do_commit else 'da pasta'}, com {a.atraso} s de atraso: "
          f"passou {passou} de {a.vezes}")
    return 0 if passou == a.vezes else 1


if __name__ == "__main__":
    sys.exit(main())
