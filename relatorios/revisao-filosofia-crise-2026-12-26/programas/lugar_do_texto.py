"""Onde o texto ficou em cada pagina cheia do PDF editado: distancia ate a dobra do livro (margem de dentro)
e altura do cabecalho. So le. Uso: lugar_do_texto.py <pdf> <saida.csv>
Margem de dentro = direita nas pares, esquerda nas impares. A coluna do texto e o maior trecho seguido de colunas
com tinta (buracos de ate 4 mm): o risco da lombada, a uns 8 mm, nao entra. Altura = primeira linha com 8% de tinta
na faixa do meio (30% a 70% da largura), sem contar os 5 mm de cima."""
import sys, csv, fitz, numpy as np
d = fitz.open(sys.argv[1]); r = []; mm = 25.4 / 100
for i, p in enumerate(d):
    x = p.get_pixmap(dpi=100, colorspace=fitz.csGRAY)
    a = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128
    n = i + 1
    c = np.where(a[int(35/mm):int(-25/mm)].sum(0) > 0.03 * a.shape[0])[0]
    if len(c) < 50: continue
    t = max(np.split(c, np.where(np.diff(c) > 4 / mm)[0] + 1), key=len)
    if not 95 <= (t[-1] - t[0]) * mm <= 112: continue
    e, f = t[0] * mm, (x.w - 1 - t[-1]) * mm
    l = a[int(5/mm):, int(x.w*.3):int(x.w*.7)].mean(1)
    y = np.where(l > .08)[0]
    r.append((n, round(e, 1), round(f, 1), round(f if n % 2 == 0 else e, 1), round(y[0] * mm + 5, 1)))
csv.writer(open(sys.argv[2], "w", newline="")).writerows([("p", "esq", "dir", "dentro", "alto")] + r)
D = {q[0]: q for q in r}
v = np.array([q[3] for q in r]); print("paginas cheias", len(r), "margem de dentro: mediana %.0f, de %.0f a %.0f mm" % (np.median(v), v.min(), v.max()))
print("7 mm ou mais longe do costume:", "; ".join("%d (%.0f)" % (q[0], q[3]) for q in r if abs(q[3] - np.median(v)) >= 7))
h = [q for q in r if q[4] < 45]; w = np.array([q[4] for q in h])
print("alto do cabecalho: mediana %.0f, p5 %.0f p95 %.0f, min %.0f max %.0f" % (np.median(w), *np.percentile(w, [5, 95]), w.min(), w.max()))
fv = [(n, abs(D[n][3] - D[n+1][3]), abs(D[n][4] - D[n+1][4])) for n in D if n % 2 and n + 1 in D and D[n][4] < 45 and D[n+1][4] < 45]
print("folhas com as duas paginas cheias", len(fv), "| de lado 5+ mm:", sum(1 for q in fv if q[1] >= 5), "| 10+:", [q[0] for q in fv if q[1] >= 10], "| altura 5+ mm:", [(q[0], round(q[2])) for q in fv if q[2] >= 5])
