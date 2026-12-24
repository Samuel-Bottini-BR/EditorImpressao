"""Compara o livro aberto no scan e no PDF: em cada folha do scan estão as duas páginas que ficam de frente uma para a
outra (página N do PDF = metade N+1; a folha k tem as páginas 2k-2, à esquerda, e 2k-1, à direita). Mede, nas duas
metades do scan e nas duas páginas do PDF, a altura da primeira linha e da última linha (faixa do meio, 25% a 75% da
largura, em mm do alto). Se a diferença de altura entre as duas páginas é a mesma no scan e no PDF, o par está como no
livro; se não é, uma das páginas saiu do lugar. Só lê os PDFs.

Uso: python pares_no_scan_e_no_pdf.py <original.pdf> <editado.pdf> [limiar_mm]
"""
import sys

import fitz
import numpy as np

DPI = 100
MM = 25.4 / DPI


def linhas(a):
    h, w = a.shape
    faixa = a[:, int(w * 0.25):int(w * 0.75)]
    lin = np.where(faixa.sum(1) >= 3)[0]
    if len(lin) == 0:
        return None
    return lin[0] * MM, lin[-1] * MM


def cinza(pagina):
    pix = pagina.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128


def main(o_pdf, e_pdf, limiar=4.0):
    od, ed = fitz.open(o_pdf), fitz.open(e_pdf)
    print("folha  pag_esq pag_dir | primeira linha: dif scan  dif pdf  -> sobra | ultima linha: dif scan  dif pdf -> sobra")
    for k in range(2, od.page_count + 1):
        L, R = 2 * k - 2, 2 * k - 1
        if R > ed.page_count:
            break
        s = cinza(od[k - 1])
        meio = s.shape[1] // 2
        sl, sr = linhas(s[:, :meio]), linhas(s[:, meio:])
        pl, pr = linhas(cinza(ed[L - 1])), linhas(cinza(ed[R - 1]))
        if None in (sl, sr, pl, pr):
            continue
        d1s, d1p = sr[0] - sl[0], pr[0] - pl[0]
        d2s, d2p = sr[1] - sl[1], pr[1] - pl[1]
        marca = "  <==" if abs(d1p - d1s) >= limiar or abs(d2p - d2s) >= limiar else ""
        print(f"{k:4d}  {L:5d} {R:5d}  | {d1s:7.1f} {d1p:7.1f} -> {d1p - d1s:6.1f} | {d2s:7.1f} {d2p:7.1f} -> "
              f"{d2p - d2s:6.1f}{marca}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 4.0)
