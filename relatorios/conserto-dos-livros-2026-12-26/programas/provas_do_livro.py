"""A prova de um livro acertado: compara o PDF novo com o de hoje, página por página, e monta o lado a lado das mexidas.

Uso: python provas_do_livro.py <novo.pdf> <hoje.pdf> <original.pdf> <mapa.json> <rótulo> "<lista: páginas do PDF de hoje>" \
        ["<tiradas: páginas do PDF de hoje>"]
- <mapa.json>: o do PDF NOVO (página do PDF -> folha e metade do original), gravado pelo `continuar`.
- Fora da lista, a página tem de sair igual ponto por ponto (mesmo tamanho e mesma imagem). As que não saírem são ditas uma
  por uma, com quantos pontos mudaram.
- Da lista: grava conf/<rótulo>-prova-N.png com três colunas por página: o original | hoje | novo, na mesma escala, com o
  contorno da folha (para ver o tamanho). Eu abro todas.
Só lê os PDFs. Arriscado: dar por igual uma página que não foi comparada (o total comparado é dito no fim).
"""
import collections
import json
import sys

import cv2
import fitz
import numpy as np

from comparar_pdfs import imagem
from lugares import CONF


def nums(t):
    out = []
    for p in [x for x in t.replace(" ", "").split(",") if x]:
        a, _, b = p.partition("-")
        out += range(int(a), int(b or a) + 1)
    return out


novo, hoje, orig = (fitz.open(a) for a in sys.argv[1:4])
mapa = json.load(open(sys.argv[4], encoding="utf-8"))
rot, lista = sys.argv[5], nums(sys.argv[6])
tiradas = nums(sys.argv[7]) if len(sys.argv) > 7 else []
resto = [n for n in range(1, len(hoje) + 1) if n not in tiradas]
print("páginas: hoje", len(hoje), "tiradas", len(tiradas), "novo", len(novo), "OK" if len(resto) == len(novo) else "NÃO BATE")
tam = lambda d: collections.Counter((round(p.rect.width / 72 * 25.4, 1), round(p.rect.height / 72 * 25.4, 1)) for p in d).most_common()
print("tamanhos hoje (mm):", tam(hoje)); print("tamanhos novo (mm):", tam(novo))
fora, iguais, iguais_na_lista = [], 0, []
for k, n in enumerate(resto):
    if k >= len(novo):
        break
    i1, t1, k1 = imagem(novo, k)
    i2, t2, k2 = imagem(hoje, n - 1)
    ig = t1 == t2 and i1.shape == i2.shape and k1 == k2 and np.array_equal(i1, i2)
    if ig:
        iguais += 1
        if n in lista:
            iguais_na_lista.append(n)
    elif n not in lista:
        dif = "outro tamanho" if i1.shape != i2.shape else f"{int(np.count_nonzero(np.any(i1 != i2, axis=2)))} pontos"
        fora.append(n)
        if len(fora) <= 12:
            print(f"  FORA DA LISTA e mudou: p. {n} (nova {k + 1}): {dif}; {t2} -> {t1}")
print(f"comparadas {len(resto)}; iguais ponto por ponto {iguais}; fora da lista e mudaram: {len(fora)} {fora}")
print("da lista e NÃO mudaram:", iguais_na_lista)

E = 62 / 72                                     # escala do lado a lado (pontos por polegada / 72)
figs = []
for n in lista:
    if n in tiradas:
        continue
    k = resto.index(n)
    folha, metade = mapa[k][1], mapa[k][2]
    def fig(doc, i, clip=None):
        px = doc[i].get_pixmap(matrix=fitz.Matrix(E, E), clip=clip, colorspace=fitz.csRGB)
        a = np.frombuffer(px.samples, np.uint8).reshape(px.h, px.w, 3)[..., ::-1].copy()
        return cv2.copyMakeBorder(a, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=(0, 0, 255))
    r = orig[folha - 1].rect
    clip = None
    if metade == "esquerda":
        clip = fitz.Rect(r.x0, r.y0, r.x0 + r.width * .53, r.y1)
    elif metade == "direita":
        clip = fitz.Rect(r.x0 + r.width * .47, r.y0, r.x1, r.y1)
    tres = [fig(orig, folha - 1, clip), fig(hoje, n - 1), fig(novo, k)]
    if metade == "branco":
        tres[0] = np.full((60, 90, 3), 200, np.uint8)
        cv2.putText(tres[0], "em branco", (4, 34), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 0, 0), 1)
    A = max(t.shape[0] for t in tres)
    lin = np.hstack([cv2.copyMakeBorder(t, 0, A - t.shape[0], 3, 3, cv2.BORDER_CONSTANT, value=(150, 150, 150)) for t in tres])
    lin = cv2.copyMakeBorder(lin, 20, 4, 4, 8, cv2.BORDER_CONSTANT, value=(150, 150, 150))
    cv2.putText(lin, f"p. {n}: original | hoje | novo" + (f" (nova p. {k + 1})" if k + 1 != n else ""), (6, 14), cv2.FONT_HERSHEY_SIMPLEX, .45, (180, 0, 0), 1)
    figs.append(lin)
A, L = max([f.shape[0] for f in figs]), max([f.shape[1] for f in figs])
figs = [cv2.copyMakeBorder(f, 0, A - f.shape[0], 0, L - f.shape[1], cv2.BORDER_CONSTANT, value=(150, 150, 150)) for f in figs]
for g in range(0, len(figs), 6):
    gr = figs[g:g + 6]
    while len(gr) % 2:
        gr.append(np.full_like(figs[0], 150))
    cam = CONF / f"{rot}-prova-{g // 6 + 1}.png"
    cv2.imwrite(str(cam), np.vstack([np.hstack(gr[i:i + 2]) for i in range(0, len(gr), 2)]))
    print(cam)
