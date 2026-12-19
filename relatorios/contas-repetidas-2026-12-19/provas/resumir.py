"""Resume o que contar.py anotou: as contas feitas mais de uma vez com a MESMA entrada, de fora para dentro.

Uso: python resumir.py PASTA [pagina] [filtro] [--tudo]
Uma conta repetida dentro de outra que ja e repetida aparece so com --tudo (ela some junto com a de fora)."""
import comum  # noqa: F401  (a saida em UTF-8)

import json
import sys
from collections import defaultdict
from pathlib import Path


def repetidas(dados: dict, tudo: bool = False) -> list[dict]:
    chamadas = dados["chamadas"]
    grupos = defaultdict(list)
    for c in chamadas:
        grupos[c["funcao"], c["soma"]].append(c)
    de_novo = {c["n"] for g in grupos.values() for c in g[1:]}        # a segunda vez em diante
    saida = []
    for (funcao, _soma), g in grupos.items():
        if len(g) < 2:
            continue
        # conta as vezes que sobram quando as de fora, ja repetidas, saem
        sobra = [c for c in g[1:] if not any(d in de_novo for d in c["dentro_de"])]
        if not sobra and not tudo:
            continue
        dono = {}
        for c in g:
            dono[c["n"]] = (chamadas[c["dentro_de"][-1]]["funcao"] if c["dentro_de"] else "-")
        saida.append({"funcao": funcao, "vezes": len(g), "a_mais": len(sobra), "pontos": g[0]["pontos"],
                      "quem": [f"{c['quem']}" for c in g]})
    saida.sort(key=lambda r: (-r["pontos"] * r["a_mais"], r["funcao"]))
    return saida


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for arquivo in sorted(Path(args[0]).glob("*.json")):
        if any(a not in arquivo.stem for a in args[1:]):
            continue
        d = json.loads(arquivo.read_text(encoding="utf-8"))
        pagina = d["forma"][0] * d["forma"][1]
        print(f"\n=== {d['pagina']} {d['filtro']} {d['forma']} igual={d['embrulho_nao_mudou_a_pagina']['iguais']} "
              f"chamadas={len(d['chamadas'])}")
        for r in repetidas(d, "--tudo" in sys.argv):
            print(f"{r['vezes']}x (+{r['a_mais']}) {r['funcao']} [{r['pontos'] / pagina:.2f} da pagina] <- {' | '.join(r['quem'])}")
