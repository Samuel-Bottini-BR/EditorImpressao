"""Procura, nos PDFs com texto por dentro, saltos no número impresso das páginas (D-1116).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/numeros_das_paginas.py ID [ID ...]

Por que existe: comparar dois arquivos só mostra o que um tem e o outro não; se os DOIS perderam a mesma página, a
comparação não vê. Aqui, em cada arquivo, leio o número impresso no alto de cada página (o primeiro número de 1 a 3
algarismos na primeira linha do texto) e aponto onde a sequência pula (ex.: 335 e logo depois 341), quando as duas
leituras vizinhas confirmam o salto. O OCR erra números: cada salto apontado é conferido a olho antes de virar aviso.
Só lê os livros. Imprime os saltos.
"""
import json
import re
import sys
from pathlib import Path

import fitz

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"


def numeros(caminho):
    out = []
    with fitz.open(caminho) as d:
        for i, p in enumerate(d):
            linhas = [x.strip() for x in (p.get_text() or "").split("\n") if x.strip()]
            cab = " ".join(linhas[:2]) if linhas else ""
            m = re.findall(r"(?<![\dIVXLC])(\d{1,3})(?!\d)", cab)
            out.append(int(m[0]) if m else None)
    return out


def saltos(nums):
    """Saltos confirmados: a página i e a i+1 lidas, i+1 - i > 1, e a i-1 e a i+2 seguem cada uma o seu lado."""
    achados = []
    for i in range(1, len(nums) - 2):
        a0, a, b, b1 = nums[i - 1], nums[i], nums[i + 1], nums[i + 2]
        if None in (a0, a, b, b1):
            continue
        if a - a0 == 1 and b1 - b == 1 and b - a > 1 and b - a < 60:
            achados.append((i + 1, a, i + 2, b))
    return achados


def main(argv):
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    for ident in argv:
        s = saltos(numeros(regs[ident]["caminho"]))
        print(ident, "saltos (pág. do PDF, número impresso → pág. do PDF, número impresso):", s, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
