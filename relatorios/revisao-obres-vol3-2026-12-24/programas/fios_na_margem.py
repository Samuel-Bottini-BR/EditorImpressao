"""Procura, nas margens de cada página do PDF editado, fios finos (riscos retos, verticais ou horizontais) que podem ser
a beirada da folha ou a sombra do scan que ficou sem corte. Livro sem corte (só "Margens iguais") guarda a beirada da
folha do scan; um fio cinza fino passa pelo `riscas.py` de quem edita (skill editar-livros, seção 6).

Como faz: desenha a página a 100 pontos por polegada; acha o bloco de texto (linhas e colunas com pelo menos 3 pontos
abaixo de 128); nas faixas fora do bloco (com 3 mm de folga), procura colunas (ou linhas) que somem pelo menos 8 mm de
pontos mais claros que a letra mas mais escuros que o papel (abaixo de 230), mesmo interrompidos: o fio da beirada sai
cinza e tracejado (Obres vol. 3, p. 276: cinza 160 a 170, 8 mm de pontos espalhados em 6 cm; a primeira versão, que
pedia 8 mm contínuos abaixo de 215, não o achou). Diz a página, o lado, onde fica, quanto soma e de onde a onde vai.
Só lê o PDF; quem decide se é defeito é o olho, na imagem.

Uso: python fios_na_margem.py <editado.pdf> <saida.csv>
"""
import csv
import sys

import fitz
import numpy as np

DPI = 100
MM = 25.4 / DPI
MIN_MM = 8


def main(pdf, saida):
    d = fitz.open(pdf)
    linhas = []
    for n, p in enumerate(d, 1):
        pix = p.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
        a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
        t = a < 128
        lin = np.where(t.sum(1) >= 3)[0]
        col = np.where(t.sum(0) >= 3)[0]
        h, w = a.shape
        folga = int(3 / MM)
        if len(lin) and len(col):
            y0, y1, x0, x1 = lin[0] - folga, lin[-1] + folga, col[0] - folga, col[-1] + folga
        else:
            y0, y1, x0, x1 = h // 2, h // 2, w // 2, w // 2
        escuro = a < 230
        minimo = int(MIN_MM / MM)
        for lado, xs in (("esquerda", range(0, max(x0, 0))), ("direita", range(min(x1, w), w))):
            for x in xs:
                pts = np.where(escuro[:, x])[0]
                if len(pts) >= minimo:
                    linhas.append([n, lado, f"{x * MM:.1f}", f"{len(pts) * MM:.1f}",
                                   f"{pts[0] * MM:.1f}-{pts[-1] * MM:.1f}"])
                    break
        for lado, ys in (("cima", range(0, max(y0, 0))), ("baixo", range(min(y1, h), h))):
            for y in ys:
                pts = np.where(escuro[y, :])[0]
                if len(pts) >= minimo:
                    linhas.append([n, lado, f"{y * MM:.1f}", f"{len(pts) * MM:.1f}",
                                   f"{pts[0] * MM:.1f}-{pts[-1] * MM:.1f}"])
                    break
    with open(saida, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["pagina", "lado", "posicao_mm", "soma_mm", "de_a_mm"])
        wr.writerows(linhas)
    print(len(linhas), "fios;", sorted({l[0] for l in linhas}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
