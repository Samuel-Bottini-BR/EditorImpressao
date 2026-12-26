"""Pagina do impresso -> paginas do digitado onde o texto dela esta. Uso: ligar_paginas.py <dif.json>
(Da conferencia das Filosofias; mudou: so valem os trechos de 3 palavras iguais ou mais, para uma palavra solta nao puxar a pagina.)"""
import json, sys

def ligacao(D):
    A, B = D["A"], D["B"]; r = {}
    for t, a, b, c, d in D["ops"]:
        if t == "equal" and b - a >= 3:
            for k in range(b-a): r.setdefault(A[a+k]["pg"], []).append(B[c+k]["d"])
    return {pg: (min(v), max(v), len(v)) for pg, v in r.items()}

if __name__ == "__main__":
    for pg, (a, b, n) in sorted(ligacao(json.load(open(sys.argv[1], encoding="utf-8"))).items()): print(pg, a, b, n, end=" | ")
