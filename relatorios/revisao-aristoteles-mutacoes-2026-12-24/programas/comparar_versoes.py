"""Compara as duas versões editadas página por página: o tamanho da página e a imagem desenhada (a 100 pontos por
polegada, em tons de cinza). Diz quais páginas são iguais ponto a ponto e quais diferem, e quanto. Só lê os PDFs.
Uso: python comparar_versoes.py <com_fio.pdf> <fio_tirado.pdf>
"""
import sys
import fitz
import numpy as np


def main(a, b):
    da, db = fitz.open(a), fitz.open(b)
    assert da.page_count == db.page_count, (da.page_count, db.page_count)
    iguais, difs = [], []
    for i in range(da.page_count):
        pa, pb = da[i], db[i]
        if pa.rect != pb.rect:
            difs.append((i + 1, "tamanho", pa.rect, pb.rect))
            continue
        xa = pa.get_pixmap(dpi=100, colorspace=fitz.csGRAY, alpha=False)
        xb = pb.get_pixmap(dpi=100, colorspace=fitz.csGRAY, alpha=False)
        A = np.frombuffer(xa.samples, np.uint8).astype(int)
        B = np.frombuffer(xb.samples, np.uint8).astype(int)
        n = int((np.abs(A - B) > 40).sum())
        if n == 0:
            iguais.append(i + 1)
        else:
            difs.append((i + 1, "imagem", n))
    print("iguais:", len(iguais))
    print("diferentes:", len(difs))
    for d in difs:
        print(" ", d)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
