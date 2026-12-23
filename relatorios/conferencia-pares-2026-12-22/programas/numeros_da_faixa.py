"""Conferente (22/12/2026): os numeros lidos no alto e no pe de cada pagina de uma faixa. So le.
Uso: python numeros_da_faixa.py LUL-069 350-370"""
import sys, pymupdf
from ficha import caminhos
from numeracao import candidatos
ident, faixa = sys.argv[1], sys.argv[2]
a, b = (int(x) for x in faixa.split("-"))
d = pymupdf.open(caminhos()[ident])
print(ident, " ".join(f"{p}:{sorted(candidatos(d[p-1]))}" for p in range(a, min(b, d.page_count) + 1)))
