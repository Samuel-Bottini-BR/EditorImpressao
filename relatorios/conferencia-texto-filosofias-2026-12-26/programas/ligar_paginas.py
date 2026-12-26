"""Pagina do impresso -> paginas do digitado onde o texto dela esta, e onde comeca cada capitulo. Uso: ligar_paginas.py <saida.json> [capitulos]"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")

def ligacao(D):
    A, B = D["A"], D["B"]; r = {}
    for t, a, b, c, d in D["ops"]:
        if t == "equal":
            for k in range(b-a): r.setdefault(A[a+k]["pg"], []).append(B[c+k]["d"])
    return {pg: (min(v), max(v), len(v)) for pg, v in r.items()}

if __name__ == "__main__":
    D = json.load(open(sys.argv[1], encoding="utf-8"))
    if len(sys.argv) > 2:
        A, B = D["A"], D["B"]; i2b = {}
        for t, a, b, c, d in D["ops"]:
            for k in range(b-a): i2b[a+k] = c + min(k, max(d-c-1, 0))
        for i, x in enumerate(A):
            if x["n"] in ("dialogo", "dialogos", "prologo") and x["t"].isupper():
                print(f"p.{x['pg']} -> d.{B[i2b[i]]['d']}: "+" ".join(y["t"] for y in B[max(0,i2b[i]-1):i2b[i]+8]))
    else:
        for pg, (a, b, n) in sorted(ligacao(D).items()): print(pg, a, b, n, end=" | ")
