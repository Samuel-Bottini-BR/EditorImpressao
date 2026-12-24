"""Mede, na metade do scan de onde saiu cada página do PDF editado, a altura (em mm) da primeira e da última linha de
tinta, só na faixa do meio da metade (17% a 86% da largura, para não contar a sombra da lombada nem a beirada).
Serve para comparar com o PDF editado: se a última linha de uma abertura de capítulo está na mesma altura que a das
páginas cheias no scan, mas mais alta no editado, o bloco subiu. Página N do PDF = metade N+1 do scan (tomo 3).
Só lê o PDF. Uso: python altura_do_bloco_no_scan.py <original.pdf> <paginas separadas por vírgula>
"""
import sys
import fitz
import numpy as np

def main(pdf, paginas):
    d = fitz.open(pdf)
    dpi = 100
    mm = 25.4 / dpi
    for n in paginas:
        h = n + 1
        folha = (h + 1) // 2
        pix = d[folha - 1].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False)
        a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
        w = a.shape[1] // 2
        meia = a[:, :w] if h % 2 == 1 else a[:, w:]
        faixa = meia[:, int(w * 0.17):int(w * 0.86)] < 128
        lin = np.where(faixa.sum(1) >= 3)[0]
        print(f"PDF {n}: primeira linha {lin[0]*mm:.1f} mm, ultima linha {lin[-1]*mm:.1f} mm (do alto do scan)")

if __name__ == "__main__":
    main(sys.argv[1], [int(x) for x in sys.argv[2].split(",")])
