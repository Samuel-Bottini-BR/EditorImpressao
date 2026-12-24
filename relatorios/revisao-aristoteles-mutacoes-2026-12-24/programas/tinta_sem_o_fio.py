"""Nas páginas em que as duas versões diferem, confere se o corte à mão tirou alguma coisa além do fio: conta a tinta
da página "com o fio" sem as colunas do fio (nos 22 mm de cada beirada, as colunas com uma sequência vertical de tinta
de mais de 6 mm) e compara com a tinta da página "fio tirado". Se a diferença é perto de zero, só o fio saiu. Mostra
também onde fica o bloco de texto (primeira e última tinta da faixa do meio) nas duas. Só lê os PDFs.

Uso: python tinta_sem_o_fio.py <com_fio.pdf> <fio_tirado.pdf> <páginas separadas por vírgula>
"""
import sys

import fitz
import numpy as np

from medir_cabecalho_e_fio import maior_corrida, DPI, MM


def img(p):
    pix = p.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128


def main(a_pdf, b_pdf, paginas):
    da, db = fitz.open(a_pdf), fitz.open(b_pdf)
    borda, falha, lim = int(22 / MM), int(1 / MM), int(6 / MM)
    for n in paginas:
        a, b = img(da[n - 1]).copy(), img(db[n - 1])
        w = a.shape[1]
        for c in list(range(borda)) + list(range(w - borda, w)):
            if maior_corrida(a[:, c], falha) > lim:
                a[:, max(0, c - 2):c + 3] = False
        ta, tb = int(a.sum()), int(b.sum())
        print(f"p. {n}: tinta com o fio (sem o fio) {ta}, fio tirado {tb}, diferença {100 * (tb - ta) / max(ta, 1):+.2f}%")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")])
