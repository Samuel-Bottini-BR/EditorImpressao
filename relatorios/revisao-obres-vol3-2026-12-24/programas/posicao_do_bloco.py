"""Compara, em cada página, onde fica o bloco de texto no original e no editado: a distância (em mm) da primeira e da
última linha de tinta ao alto da página, e a altura do bloco. Serve para achar o erro dos tomos 1 e 3 do Filosofia
Concreta (cabeçalho que desce nas páginas curtas, abertura que sobe): se o editado só põe margens em volta da página
inteira, a diferença "editado - original" é a mesma em todas as páginas; se o bloco foi empurrado, ela muda.

Tinta: no original (papel amarelado) é o que fica 60 abaixo da mediana da página; no editado (papel branco), abaixo de
128. Só conta linhas com pelo menos 3 pontos de tinta na faixa do meio (15% a 85% da largura), para não pegar a sombra
da beirada nem pontinhos soltos. Só lê os PDFs.

Uso: python posicao_do_bloco.py <original.pdf> <editado.pdf> <ligacao.csv> <saida.csv>
"""
import csv
import sys

import fitz
import numpy as np

DPI = 60
MM = 25.4 / DPI


def bloco(pag, original):
    pix = pag.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width).astype(np.int16)
    limiar = (np.median(a) - 60) if original else 128
    w = a.shape[1]
    faixa = a[:, int(w * 0.15):int(w * 0.85)] < limiar
    lin = np.where(faixa.sum(1) >= 3)[0]
    if len(lin) == 0:
        return None
    return lin[0] * MM, lin[-1] * MM


def main(orig, edit, lig_csv, saida):
    lig = {int(r["editado"]): int(r["original"]) for r in csv.DictReader(open(lig_csv, encoding="utf-8"))}
    od, ed = fitz.open(orig), fitz.open(edit)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["editado", "original", "cima_orig", "baixo_orig", "cima_edit", "baixo_edit", "dif_cima", "dif_baixo"])
        for n in range(1, ed.page_count + 1):
            j = lig[n]
            bo, be = bloco(od[j - 1], True), bloco(ed[n - 1], False)
            if bo is None or be is None:
                w.writerow([n, j, "", "", "", "", "", ""])
                continue
            w.writerow([n, j, f"{bo[0]:.1f}", f"{bo[1]:.1f}", f"{be[0]:.1f}", f"{be[1]:.1f}",
                        f"{be[0] - bo[0]:.1f}", f"{be[1] - bo[1]:.1f}"])


if __name__ == "__main__":
    main(*sys.argv[1:5])
