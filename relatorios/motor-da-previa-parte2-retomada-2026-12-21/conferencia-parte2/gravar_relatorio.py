"""Conferencia da segunda parte da previa (verificador, 22/12/2026), item 5: grava o relatorio
conferencia-parte2 nos tres formatos (relatorio.gravar). O texto esta em texto-do-relatorio.md, nesta pasta."""
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent
sys.path.insert(0, str(PASTA.parents[2]))
import relatorio  # noqa: E402

texto = (PASTA / "texto-do-relatorio.md").read_text(encoding="utf-8")
saida = relatorio.gravar(texto, PASTA.parent / "conferencia-parte2",
                         titulo="Conferência da segunda parte da prévia")
for k, v in saida.items():
    print(k, v)
