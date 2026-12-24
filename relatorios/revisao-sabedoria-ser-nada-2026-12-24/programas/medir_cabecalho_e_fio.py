"""Duas medidas, em todas as páginas das duas versões editadas (só lê os PDFs):

1. Altura do cabeçalho: a primeira linha de tinta na faixa do meio da página (25% a 75% da largura, para não contar o
   fio da beirada nem os números da margem), em mm do alto. E a última linha, em mm do pé.
2. Fio na beirada: em cada lado (os 22 mm de fora, à esquerda e à direita), a coluna com a maior sequência vertical de
   tinta (com até 1 mm de falha permitido), em mm. Um fio da sombra da lombada dá dezenas de mm; um ponto solto, < 2 mm.

Uso: python medir_cabecalho_e_fio.py <com_fio.pdf> <fio_tirado.pdf> <saida.csv>
"""
import csv
import sys

import fitz
import numpy as np

DPI = 100
MM = 25.4 / DPI


def maior_corrida(col, falha):
    """Maior sequência de True numa coluna, aceitando buracos de até `falha` pontos."""
    melhor = atual = buraco = 0
    for v in col:
        if v:
            atual += 1 + buraco
            buraco = 0
            melhor = max(melhor, atual)
        elif atual:
            buraco += 1
            if buraco > falha:
                atual = buraco = 0
    return melhor


def medir(pagina):
    pix = pagina.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128
    h, w = a.shape
    faixa = a[:, int(w * 0.25):int(w * 0.75)]
    lin = np.where(faixa.sum(1) >= 3)[0]
    topo = lin[0] * MM if len(lin) else None
    pe = (h - 1 - lin[-1]) * MM if len(lin) else None
    borda = int(22 / MM)
    falha = int(1 / MM)
    fios = []
    for lado in (a[:, :borda], a[:, w - borda:]):
        fios.append(max(maior_corrida(lado[:, c], falha) for c in range(lado.shape[1])) * MM)
    return topo, pe, fios[0], fios[1]


def main(a_pdf, b_pdf, saida):
    da, db = fitz.open(a_pdf), fitz.open(b_pdf)
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pagina", "fio_topo_mm", "fio_pe_mm", "fio_fio_esq_mm", "fio_fio_dir_mm",
                    "tirado_topo_mm", "tirado_pe_mm", "tirado_fio_esq_mm", "tirado_fio_dir_mm"])
        for i in range(da.page_count):
            r = [i + 1]
            for d in (da, db):
                t, p, fe, fd = medir(d[i])
                r += ["" if t is None else f"{t:.1f}", "" if p is None else f"{p:.1f}", f"{fe:.1f}", f"{fd:.1f}"]
            w.writerow(r)


if __name__ == "__main__":
    main(*sys.argv[1:4])
