"""Conferente (22/12/2026): o comeco e o fim de cada arquivo, pelo texto (paginas vazias aparecem como '-').
Uso: python pontas.py N_INICIO N_FIM ID [ID...]"""
import sys, pymupdf
from ficha import caminhos
a, b = int(sys.argv[1]), int(sys.argv[2])
c = caminhos()
for ident in sys.argv[3:]:
    d = pymupdf.open(c[ident]); n = d.page_count
    def t(p):
        s = " ".join(d[p].get_text().split())
        return s[:70] if s else "-"
    print(f"== {ident} ({n})")
    print("  INICIO: " + " | ".join(f"{p+1}:{t(p)}" for p in range(min(a, n))))
    print("  FIM:    " + " | ".join(f"{p+1}:{t(p)}" for p in range(max(0, n - b), n)))
