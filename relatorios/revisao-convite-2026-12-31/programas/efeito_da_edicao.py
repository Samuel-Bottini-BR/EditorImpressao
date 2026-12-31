"""Junta, para cada página, quanto o texto está fora do lugar para o lado no PDF (contra o meio do livro) e quanto o scan já trazia, medido
da dobra ao texto. A diferença é o que a edição mexeu. Sinal +: o texto foi para a direita. Só lê.
Uso: python efeito_da_edicao.py <pasta com lugar_papel.csv e dobra.txt (saída do dobra_entre_textos.py)> [mm mínimos no PDF = 4]
"""
import csv, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
S = sys.argv[1]; MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
L = {int(r["p"]): (float(r["esq"]), float(r["dir"])) for r in csv.DictReader(open(S + "/lugar_papel.csv"))}; G = {}
for l in open(S + "/dobra.txt", encoding="utf-8", errors="replace"):
    m = re.match(r"folha (\d+) \(p\. (\d+) e \d+\).*dif ([+-][\d.]+) mm.*folga esq (\S+) dir (\S+)", l)
    if not m: continue
    n, d = int(m[2]), float(m[3])
    if m[4] != "-": G[n] = (float(m[4]) - d, d, int(m[1]))        # da dobra ao fim do texto da esquerda
    if m[5] != "-": G[n + 1] = (float(m[5]) + d, d, int(m[1]))    # da dobra ao começo do texto da direita
med = {k: (np.median([(L[n][0] + L[n][1]) / 2 for n in L if n % 2 == k and n > 12]), np.median([G[n][0] for n in G if n % 2 == k and n > 12])) for k in (0, 1)}
print("meio do livro (meio do texto no PDF, folga até a dobra no scan):", med)
for n in sorted(L):
    a = (L[n][0] + L[n][1]) / 2 - med[n % 2][0]
    if n not in G:
        if abs(a) >= MIN: print(f"p. {n}: no PDF {a:+.1f}; sem medida no scan")
        continue
    b = (G[n][0] - med[n % 2][1]) * (-1 if n % 2 == 0 else 1)
    if abs(a) >= MIN: print(f"p. {n} (folha {G[n][2]}): no PDF {a:+.1f}; no scan {b:+.1f}; a edição mexeu {a - b:+.1f}; linha {G[n][1]:+.1f} mm da dobra")
