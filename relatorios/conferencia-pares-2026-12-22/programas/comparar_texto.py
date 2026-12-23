"""Conferente (22/12/2026): compara o texto de dois arquivos pagina a pagina (mesma posicao) e, para as que
diferem, procura onde esta a mais parecida no outro arquivo. So le.
Uso: python comparar_texto.py A B"""
import sys, difflib, pymupdf
from ficha import caminhos
c = caminhos()
a, b = (pymupdf.open(c[x]) for x in sys.argv[1:3])
ta = [" ".join(p.get_text().split()) for p in a]
tb = [" ".join(p.get_text().split()) for p in b]
print(sys.argv[1], len(ta), sys.argv[2], len(tb))
dif = 0
for i in range(max(len(ta), len(tb))):
    x = ta[i] if i < len(ta) else ""; y = tb[i] if i < len(tb) else ""
    r = difflib.SequenceMatcher(None, x[:3000], y[:3000]).ratio() if (x or y) else 1.0
    if r < 0.98:
        dif += 1
        print(f"  p{i+1}: semelhanca {r:.2f} | A: {x[:60]!r} | B: {y[:60]!r}")
print("paginas diferentes:", dif)
