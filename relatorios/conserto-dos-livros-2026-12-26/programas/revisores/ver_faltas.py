"""Desenha o que o `o_que_sumiu.py` e o `perda_junto_do_texto.py` acharam: para cada pedaço do scan que não chegou ao PDF, um
recorte de 46 x 26 mm do scan em volta dele, com o que faltou em vermelho. É para olhar tudo de uma vez, em vez de ler números.
Fora do desenho, só duas coisas que se repetem no livro e já se sabe o que são: a marca do vidro do scanner (o mesmo lugar da
folha em 10 páginas ou mais do mesmo lado) e o pedaço comprido em pé (12 mm ou mais) colado na dobra; as duas saem contadas no fim.
Uso (pelo rodar.sh): python ver_faltas.py <pasta com o.pdf, e.pdf, sumiu.txt e junto.txt>  ->  <pasta>/faltas-N.png. Só lê os PDFs.
"""
import os
import re
import sys
from collections import Counter

import cv2
import fitz
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import MM, cinza, encaixe

LARG, ALT, COLUNAS, LINHAS = 46, 26, 6, 9
pasta = sys.argv[1]


def achados(nome):
    """[(página, x, y, larg, alt)] em mm, do .txt."""
    fora = []
    for linha in open(f"{pasta}/{nome}.txt", encoding="utf-8"):
        m = re.match(r"p\. (\d+)", linha)
        if m:
            linha = re.sub(r"np\.float64\(([\d.]+)\)", r"\1", linha)
            fora += [(int(m[1]), *map(float, q)) for q in re.findall(r"\(([\d.]+), ([\d.]+), ([\d.]+), ([\d.]+)\)", linha)]
    return fora


o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf")
todos = achados("sumiu") + achados("junto")
lugar = Counter()
for p, x, y, *_ in {(a[0], round(a[1] / 5), round(a[2] / 5)) for a in todos}:
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            lugar[onde(p)[1], x + dx, y + dy] += 1
vidro = dobra = 0
mostrar = []
for p, x, y, w, h in todos:
    folha = metade(o[onde(p)[0] - 1], onde(p)[1]).width / 72 * 25.4
    perto_da_dobra = x + w > folha - 34 if onde(p)[1] == "esq" else x < 34
    if lugar[onde(p)[1], round(x / 5), round(y / 5)] >= 10 and max(w, h) < 12 and (y < 12 or y > 180):
        vidro += 1
    elif h >= 12 and h > 3 * w and perto_da_dobra:
        dobra += 1
    elif not any(p == q[0] and abs(x - q[1]) < 12 and abs(y - q[2]) < 8 for q in mostrar):
        mostrar.append((p, x, y, w, h))
mostrar.sort()
tiles, guardada = [], (0, None)
for p, x, y, w, h in mostrar:
    if guardada[0] != p:
        f, l = onde(p)
        sc, ed = cinza(o[f - 1], metade(o[f - 1], l)), cinza(e[p - 1])
        M, _ = encaixe(ed, sc)
        v = cv2.dilate(cv2.warpAffine((ed < 140).astype(np.uint8), M, sc.shape[::-1]), np.ones((9, 9), np.uint8))
        im = np.dstack([sc] * 3)
        im[(sc < 128) & (v == 0)] = (0, 0, 230)
        guardada = (p, im)
    im = guardada[1]
    A, B = int(LARG / MM), int(ALT / MM)
    cx, cy = int((x + min(w, 30) / 2) / MM), int((y + min(h, 18) / 2) / MM)
    x0, y0 = max(0, min(im.shape[1] - A, cx - A // 2)), max(0, min(im.shape[0] - B, cy - B // 2))
    t = im[y0:y0 + B, x0:x0 + A].copy()
    cv2.putText(t, f"p.{p} {'e' if onde(p)[1] == 'esq' else 'd'}", (4, 22), cv2.FONT_HERSHEY_SIMPLEX, .75, (200, 80, 0), 2)
    tiles.append(cv2.copyMakeBorder(t, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(120, 120, 120)))
for k in range(0, len(tiles), COLUNAS * LINHAS):
    q = tiles[k:k + COLUNAS * LINHAS]
    q += [np.full_like(q[0], 255)] * (-len(q) % COLUNAS)
    saida = f"{pasta}/faltas-{k // (COLUNAS * LINHAS) + 1}.png"
    cv2.imwrite(saida, np.vstack([np.hstack(q[i:i + COLUNAS]) for i in range(0, len(q), COLUNAS)]))
    print(saida)
print(f"{len(tiles)} pedaços desenhados; fora do desenho: {vidro} marcas do vidro do scanner, {dobra} sombras em pé da dobra")
from lado_a_lado import a_mao
print("cortadas à mão, em páginas do PDF (para o registro):", ", ".join(map(str, a_mao())) or "nenhuma")
