"""Grava um relatório desta tarefa nos três formatos (.md, .html, .pdf) com relatorio.gravar.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-lulio-mario-2026-12-21/programas/gravar_relatorio.py estudo [diario ...]

Para cada nome, lê `relatorios/edicao-lulio-mario-2026-12-21/<nome>.md` (escrito à mão) e chama
`relatorio.gravar(texto, <mesmo caminho sem extensão>)`, que regrava o .md igual e faz o .html e o .pdf.
Diz se o PDF saiu (a regra D-995: se não sair, a entrega diz "o PDF não foi gerado", com o erro).

Não mexe em nada do programa: só usa relatorio.py, que é o lugar único de gravar relatório.
"""

from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

import relatorio  # noqa: E402

PASTA = RAIZ / "relatorios" / "edicao-lulio-mario-2026-12-21"


def main(nomes: list[str]) -> int:
    falhou = 0
    for nome in nomes:
        fonte = PASTA / f"{nome}.md"
        texto = fonte.read_text(encoding="utf-8")
        saida = relatorio.gravar(texto, PASTA / nome)
        tem_pdf = "pdf" in saida and Path(saida["pdf"]).exists()
        print(f"{nome}: " + ", ".join(f"{k}={Path(v).name}" for k, v in saida.items())
              + ("" if tem_pdf else "  (o PDF não foi gerado)"))
        falhou += 0 if tem_pdf else 1
    return 1 if falhou else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
