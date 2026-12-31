"""Acha as páginas do PDF PRONTO em que o Preto e branco quebrou a letra (pedaço borrado do scan): a letra perde o traço
fino e sobram hastes soltas, altas e estreitas.

Uso: python borrados.py <pronto.pdf> <saida.json> [quantas páginas mostrar, 40 por padrão]

Em cada quadrado de 16 mm conta os pedaços de tinta com altura de letra e quantos deles são haste (largura menor que 38% da
altura). Texto inteiro tem uma parcela parecida no livro todo (i, l, e hastes de m); texto quebrado, bem mais. Mostra as
páginas em ordem, da pior para a melhor, com o pior quadrado (x, y em mm). É TRIAGEM: abra as páginas até onde a letra sai
inteira. (As duas primeiras medidas, de nitidez no original, davam ruído demais e deixavam escapar a pior página.) Só lê."""
import json
import sys

import cv2
import fitz
import numpy as np

pdf, saida = sys.argv[1:3]
mostra = int(sys.argv[3]) if len(sys.argv) > 3 else 40
d = fitz.open(pdf)
MM = 300 / 25.4
todas, alturas = [], []
for n, p in enumerate(d, 1):
    x = p.get_pixmap(dpi=300, colorspace=fitz.csGRAY)
    a = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w]
    _, _, s, c = cv2.connectedComponentsWithStats((a < 128).astype(np.uint8), connectivity=8)
    s, c = s[1:], c[1:]
    b = (s[:, 3] > 0.9 * MM) & (s[:, 3] < 3.2 * MM) & (s[:, 2] < 4 * MM)
    todas.append((n, s[b], c[b]))
res = []
for n, s, c in todas:
    haste = s[:, 2] < 0.38 * s[:, 3]
    qx, qy = (c[:, 0] // (16 * MM)).astype(int), (c[:, 1] // (16 * MM)).astype(int)
    pior = (0, 0, 0)
    for k in set(zip(qx.tolist(), qy.tolist())):
        m = (qx == k[0]) & (qy == k[1])
        if m.sum() >= 30:
            pior = max(pior, (round(float(haste[m].mean()), 2), k[0] * 16, k[1] * 16))
    res.append((n, *pior))
v = np.array([r[1] for r in res if r[1]])
print("parcela de hastes no pior quadrado: mediana", np.median(v), "90%", np.percentile(v, 90).round(2))
res.sort(key=lambda r: -r[1])
json.dump(res, open(saida, "w"))
for r in res[:mostra]:
    print("PDF p. %d: %.2f em (%d, %d) mm" % r)
