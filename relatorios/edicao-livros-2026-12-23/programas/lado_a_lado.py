"""Faz as comparações lado a lado de um livro (o livro original e o PDF, de longe e de perto) só com o número da página do
PDF: a folha e o lado de onde ela veio saem do mapa do livro (`rascunho/mapas/<nome>-<variante>.json`), e o resto é do
`legibilidade.py` (a mesma conta, chamada daqui). Continuação 3 (26/12): escrever os casos à mão gastava conversa.

Uso: python lado_a_lado.py <arquivo do livro> <nome> <variante> "<Título do livro>" <página>:<x0,y0,x1,y1>:<o que é> ...
     (x0..y1: o pedaço de perto, em frações da METADE da folha; vazio = a parte de cima, com o cabeçalho)
Grava prints/legibilidade-<arquivo>-1.png, -2.png... e legib/<arquivo>.json (com a variante no nome, se não for a do conteúdo). Só lê os PDFs.
"""
from __future__ import annotations

import json
import subprocess
import sys

from lugares import MAPAS
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CAMINHO = {"conteudo2": "cortada seguindo o conteúdo (as que sobraram, à mão)", "conteudo": "cortada seguindo o conteúdo", "sempre": "cortada com o corte de sempre", "semcorte": "sem corte"}


def main(livro: str, nome: str, variante: str, titulo: str, *pedidos: str) -> int:
    mapa = json.loads((MAPAS / f"{nome}-{variante}.json").read_text(encoding="utf-8"))
    casos = []
    base = livro if variante.startswith("conteudo") else f"{livro}-{variante}"
    for k, p in enumerate(pedidos, 1):
        pag, zoom, oque = p.split(":", 2)
        m = dict(zip(("pdf", "folha", "metade"), [x for x in mapa if x[0] == int(pag)][0]))
        lado = m["metade"]
        a, b = {"esquerda": (0.0, 0.5), "direita": (0.5, 1.0)}.get(lado, (0.0, 1.0))
        x0, y0, x1, y1 = [float(v) for v in zoom.split(",")] if zoom else (0.08, 0.05, 0.98, 0.3)
        casos.append({"nome": f"{base}-{k}", "livro": titulo, "oque": oque, "orig": f"livros/{livro}.pdf", "pag_orig": m["folha"],
                      "metade": [a, 0, b, 1], "final": f"pdfs/{nome}-{variante}.pdf", "pag_final": int(pag),
                      "onde_orig": f"folha {m['folha']}" + (f", à {lado}" if lado in ("esquerda", "direita") else ""),
                      "zoom_orig": [a + x0 * (b - a), y0, a + x1 * (b - a), y1],
                      "caminho": f"dividida (o do ScanTailor), endireitada, {CAMINHO.get(variante) or CAMINHO["conteudo2"]}, Preto e branco, Margens iguais"})
    arq = AQUI / "legib" / f"{base}.json"
    arq.write_text(json.dumps(casos, ensure_ascii=False, indent=1), encoding="utf-8")
    return subprocess.run([sys.executable, "-B", str(AQUI / "legibilidade.py"), "--casos", str(arq)]).returncode


if __name__ == "__main__":
    raise SystemExit(main(*sys.argv[1:]))
