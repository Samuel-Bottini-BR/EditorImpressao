"""Altura do cabecalho e lado do texto em TODAS as paginas com cabecalho (tambem as curtas), no PDF editado, e o quanto
a mesma linha estava acima ou abaixo no scan. So le. Uso: cabecalho.py <editado.pdf> <desl.csv> <saida.csv>
Cabecalho = a primeira faixa de tinta de 1,2 a 5 mm de altura com 20 mm ou mais de largura coberta.
Limite do cabecalho: 40 mm do alto (neste livro ele fica a 33; com 30 nao acha nenhum).
Lado = distancia da primeira e da ultima coluna do texto ate as beiradas (coluna com tinta em 3 linhas ou mais)."""
import sys, csv, fitz, numpy as np
D = {int(q["p"]): q for q in csv.DictReader(open(sys.argv[2]))}
d = fitz.open(sys.argv[1]); mm = 25.4 / 150; r = []
for i, p in enumerate(d):
    n = i + 1; x = p.get_pixmap(dpi=150, colorspace=fitz.csGRAY)
    a = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128
    if a.sum() < 3000: continue
    l = a.sum(1) > 0; y = 0; topo = None
    while y < x.h:
        if l[y]:
            z = y
            while z < x.h and l[z]: z += 1
            c = np.where(a[y:z].any(0))[0]
            if 1.2 <= (z - y) * mm <= 6 and len(c) * mm >= 12: topo = y * mm; break
            y = z
        y += 1
    if topo is None: continue
    c = np.where(a[int(topo / mm):].sum(0) >= 12)[0]
    primeira = np.where(l)[0][0] * mm
    r.append((n, round(topo, 1), round(primeira, 1), round(c[0] * mm, 1), round((x.w - 1 - c[-1]) * mm, 1), D[n]["dy"], D[n]["dx"]))
csv.writer(open(sys.argv[3], "w", newline="")).writerows([("p", "cabecalho", "primeira_tinta", "esq", "dir", "dy", "dx")] + r)
h = [q for q in r if q[1] < 40]; v = np.array([q[1] for q in h])
print("paginas com cabecalho", len(h), "mediana %.1f p5 %.1f p95 %.1f" % (np.median(v), *np.percentile(v, [5, 95])))
for q in h:
    if abs(q[1] - np.median(v)) > 2.2 or abs(q[3] - 17) > 2.2 or abs(q[4] - 17) > 2.2: print(q)
print("aberturas e outras:", [(q[0], q[1]) for q in r if q[1] >= 40])
