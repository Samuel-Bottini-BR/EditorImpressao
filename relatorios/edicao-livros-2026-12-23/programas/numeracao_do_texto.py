"""Numeração impressa de um livro que tem texto por dentro (as Obres, tipo A): lê o número de cada página no texto do PDF.

Uso: python numeracao_do_texto.py <pdf>
O que faz: em cada página pega as palavras da faixa do alto e do pé (12% da altura cada) que são só algarismos (1 a 3) e
escolhe a que combina com a vizinhança (a diferença "impresso - página do arquivo" mais comum nas 12 páginas em volta).
Escreve os trechos seguidos com a mesma diferença, as páginas sem número lido e as em que se leu outro número.
É TRIAGEM: onde a diferença muda, e nas páginas sem número, abre-se a página. Só lê o PDF.
"""
import re, sys
from collections import Counter
import fitz

sys.stdout.reconfigure(encoding="utf-8")
doc = fitz.open(sys.argv[1])
cand = []
for p in doc:
    h = p.rect.height
    pal = [w for w in p.get_text("words") if w[1] < .14 * h or w[3] > .88 * h]
    cand.append({int(re.sub(r"\D", "", w[4])) for w in pal if re.fullmatch(r"\W{0,2}\d{1,3}\W{0,2}", w[4])})
n = len(cand)
dif = []
for i in range(n):
    viz = Counter(c - (j + 1) for j in range(max(0, i - 8), min(n, i + 9)) for c in cand[j])
    boas = [(viz[c - (i + 1)], c - (i + 1)) for c in cand[i]]
    m = max(boas) if boas else (0, None)
    dif.append(m[1] if m[0] >= 4 else None)
# O leitor perde o "1" do começo (117 vira 17) e o "1" do meio (15 vira 5): diferença que só muda por isso é a mesma.
principal = Counter(d for d in dif if d is not None)
for i, d in enumerate(dif):
    if d is None: continue
    for k in (10, 100, 110):
        if principal[d + k] > principal[d]:
            dif[i] = d + k; break
ult = None; trechos = []
for i, d in enumerate(dif):
    if d is None: continue
    if d != ult:
        trechos.append([i + 1, i + 1, d]); ult = d
    trechos[-1][1] = i + 1
print(n, "páginas; com número confirmado:", sum(d is not None for d in dif))
for a, b, d in trechos:
    print(f"  arquivo {a} a {b}: impresso {a + d} a {b + d} (diferença {d:+d})")
print("  sem número confirmado:", [i + 1 for i, d in enumerate(dif) if d is None])
