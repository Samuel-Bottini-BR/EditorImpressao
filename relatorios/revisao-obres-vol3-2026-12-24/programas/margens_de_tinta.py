"""Mede, em cada página do PDF editado, onde fica a primeira e a última tinta de cada lado (em mm da beirada) e o
tamanho da página, para separar as páginas fora do padrão (página em branco, página curta, cabeçalho fora do lugar,
página de outro tamanho). Ideia do revisor do tomo 1 (24/12/2026). Só lê o PDF.

Uso: python margens_de_tinta.py <editado.pdf> <saida.csv>
"""
import sys, csv
import fitz
import numpy as np

def main(pdf, saida):
    d = fitz.open(pdf)
    dpi = 100
    mm = 25.4 / dpi
    linhas = []
    for i, p in enumerate(d):
        pix = p.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False)
        a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
        tinta = a < 128
        # ignora pontos soltos: linha/coluna com pelo menos 2 pontos de tinta
        lin = np.where(tinta.sum(1) >= 2)[0]
        col = np.where(tinta.sum(0) >= 2)[0]
        w_mm = p.rect.width / 72 * 25.4
        h_mm = p.rect.height / 72 * 25.4
        if len(lin) == 0:
            linhas.append([i + 1, f"{w_mm:.1f}", f"{h_mm:.1f}", "", "", "", "", f"{tinta.mean()*100:.3f}"])
            continue
        top = lin[0] * mm; bot = (a.shape[0] - 1 - lin[-1]) * mm
        esq = col[0] * mm; dir_ = (a.shape[1] - 1 - col[-1]) * mm
        linhas.append([i + 1, f"{w_mm:.1f}", f"{h_mm:.1f}", f"{top:.1f}", f"{bot:.1f}", f"{esq:.1f}", f"{dir_:.1f}",
                       f"{tinta.mean()*100:.3f}"])
    with open(saida, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pagina", "largura_mm", "altura_mm", "cima_mm", "baixo_mm", "esq_mm", "dir_mm", "tinta_pct"])
        w.writerows(linhas)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
