"""A diferença de altura entre as duas páginas de frente (par menos ímpar), no scan e no PDF, medindo a MESMA linha nos dois (primeira() do
alto_das_aberturas.py; no scan, sem descontar o alto do papel, porque as duas estão na mesma foto). Só lê. Uso: python altura_no_papel.py <pasta> <limite mm>"""
import os, sys, fitz
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alto_das_aberturas import ABERTURAS, primeira
o, e = fitz.open(sys.argv[1] + "/o.pdf"), fitz.open(sys.argv[1] + "/e.pdf"); lim = float(sys.argv[2])
for n in range(8, len(e), 2):
    try: a, b = primeira(o, e, n), primeira(o, e, n + 1)
    except Exception: print(n, "sem medida"); continue
    m = (a[0] - b[0]) - (a[1] - b[1])
    if abs(m) >= lim or (abs(a[0] - b[0]) >= lim and n + 1 not in ABERTURAS): print(f"{n} e {n + 1}: no PDF {a[0] - b[0]:+.1f}, no scan {a[1] - b[1]:+.1f}, a edição mexeu {m:+.1f}")
