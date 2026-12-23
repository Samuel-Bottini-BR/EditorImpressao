"""Conferente (22/12/2026): o comeco do texto de paginas escolhidas, para ler o que ha nelas. So le.
Uso: python texto.py LUL-039 520-534 [n_caracteres]"""
import sys, pymupdf
from ficha import caminhos
ident, faixa = sys.argv[1], sys.argv[2]
nc = int(sys.argv[3]) if len(sys.argv) > 3 else 160
a, b = (int(x) for x in faixa.split("-"))
d = pymupdf.open(caminhos()[ident])
for p in range(a, min(b, d.page_count) + 1):
    t = " ".join(d[p - 1].get_text().split())
    print(f"[{ident} p{p}] {t[:nc]}")
