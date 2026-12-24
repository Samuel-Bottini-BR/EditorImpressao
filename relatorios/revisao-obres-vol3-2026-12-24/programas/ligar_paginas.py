"""Liga cada página do PDF editado à página do original de onde ela saiu (livro de uma página por folha, tipo A, sem
corte), para o revisor saber quais páginas do original ficaram de fora. Só lê os dois PDFs.

Como faz: desenha cada página pequena (20 pontos por polegada), em tons de cinza; marca como tinta o que é bem mais
escuro que o papel da própria página (mediana - 50, para valer no original amarelado e no editado de fundo branco);
recorta a caixa da tinta, reduz a 32 x 48 e compara as páginas por correlação. Depois escolhe a ligação em ordem (a
página N+1 do editado nunca vem de uma página do original anterior à da página N) que dá a maior soma de semelhanças.
A ligação é só para achar o original de cada página; quem confirma é o olho, na imagem lado a lado.

Uso: python ligar_paginas.py <original.pdf> <editado.pdf> <saida.csv>
"""
import csv
import sys

import fitz
import numpy as np
from PIL import Image


def assinatura(pag):
    pix = pag.get_pixmap(dpi=20, colorspace=fitz.csGRAY, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width).astype(np.float32)
    tinta = a < (np.median(a) - 50)
    lin = np.where(tinta.sum(1) >= 1)[0]
    col = np.where(tinta.sum(0) >= 1)[0]
    if len(lin) < 2 or len(col) < 2:
        return None
    rec = a[lin[0]:lin[-1] + 1, col[0]:col[-1] + 1]
    v = np.asarray(Image.fromarray(rec).resize((32, 48), Image.BILINEAR), np.float32).ravel()
    v = v - v.mean()
    n = np.linalg.norm(v)
    return v / n if n > 0 else None


def main(orig, edit, saida):
    od, ed = fitz.open(orig), fitz.open(edit)
    so = [assinatura(p) for p in od]
    se = [assinatura(p) for p in ed]
    no, ne = len(so), len(se)
    sim = np.full((ne, no), -1.0, np.float32)
    for i, a in enumerate(se):
        for j, b in enumerate(so):
            if a is None and b is None:
                sim[i, j] = 0.5  # duas páginas em branco
            elif a is not None and b is not None:
                sim[i, j] = float(a @ b)
    # ligação em ordem com a maior soma (programação dinâmica)
    neg = -1e9
    best = np.full((ne, no), neg)
    de = np.zeros((ne, no), int)
    best[0] = sim[0]
    for i in range(1, ne):
        acum = np.maximum.accumulate(best[i - 1])
        arg = np.zeros(no, int)
        m, k = neg, 0
        for j in range(no):
            if best[i - 1, j] > m:
                m, k = best[i - 1, j], j
            arg[j] = k
        for j in range(1, no):
            best[i, j] = acum[j - 1] + sim[i, j]
            de[i, j] = arg[j - 1]
        best[i, 0] = neg
    j = int(np.argmax(best[-1]))
    lig = [0] * ne
    for i in range(ne - 1, -1, -1):
        lig[i] = j
        j = de[i, j]
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["editado", "original", "semelhanca", "segunda_melhor_original", "segunda_semelhanca"])
        for i, j in enumerate(lig):
            ordem = np.argsort(-sim[i])
            seg = int(ordem[0]) if int(ordem[0]) != j else int(ordem[1])
            w.writerow([i + 1, j + 1, f"{sim[i, j]:.3f}", seg + 1, f"{sim[i, seg]:.3f}"])
    usadas = set(lig)
    print("de fora:", [j + 1 for j in range(no) if j not in usadas])


if __name__ == "__main__":
    main(*sys.argv[1:4])
