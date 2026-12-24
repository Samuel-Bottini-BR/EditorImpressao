"""Para cada página em que as duas versões diferem: acha o deslocamento que encaixa o texto da página "fio tirado" sobre
a "com o fio" (busca do melhor encaixe da tinta), e lista cada mancha de tinta (pedaço ligado) da "com o fio" que não
existe na "fio tirado": onde está (mm da esquerda e do alto), o tamanho, e se está na beirada (22 mm de fora) ou dentro
da página. Mancha dentro da página que sumiu = texto ou número perdido. Grava uma imagem por página com as manchas que
sumiram pintadas de vermelho, para olhar. Só lê os PDFs.

Uso: python o_que_o_corte_tirou.py <com_fio.pdf> <fio_tirado.pdf> <pasta_imagens> <páginas>
"""
import sys
from pathlib import Path

import cv2
import fitz
import numpy as np

DPI = 100
MM = 25.4 / DPI


def img(p):
    pix = p.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128


def encaixe(a, b, raio=80):
    """Deslocamento (dy, dx) de b que mais casa com a, pela correlação das projeções de tinta."""
    def melhor(pa, pb):
        best, bd = -1, 0
        for d in range(-raio, raio + 1):
            x = np.roll(pb, d)
            s = float((pa * x).sum())
            if s > best:
                best, bd = s, d
        return bd
    w = a.shape[1]
    meio = slice(int(w * 0.25), int(w * 0.75))
    dy = melhor(a[:, meio].sum(1).astype(float), b[:, meio].sum(1).astype(float))
    dx = melhor(a.sum(0).astype(float), b.sum(0).astype(float))
    return dy, dx


def main(a_pdf, b_pdf, pasta, paginas):
    da, db = fitz.open(a_pdf), fitz.open(b_pdf)
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    borda = 22 / MM
    for n in paginas:
        a, b = img(da[n - 1]), img(db[n - 1])
        dy, dx = encaixe(a, b)
        bs = np.roll(np.roll(b, dy, 0), dx, 1)
        bs = cv2.dilate(bs.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        k, lab, st, _ = cv2.connectedComponentsWithStats(a.astype(np.uint8), 8)
        dentro = []
        beirada = 0
        cor = cv2.cvtColor((~a).astype(np.uint8) * 255, cv2.COLOR_GRAY2BGR)
        for i in range(1, k):
            x, y, w, h, area = st[i]
            m = lab[y:y + h, x:x + w] == i
            if (bs[y:y + h, x:x + w] & m).sum() >= 0.5 * area:
                continue
            cor[y:y + h, x:x + w][m] = (0, 0, 255)
            if x + w < borda or x > a.shape[1] - borda:
                beirada += area
            elif area >= 4:
                dentro.append((round(x * MM), round(y * MM), w, h, area))
        cv2.imwrite(str(pasta / f"sumiu_p{n:03d}.png"), cor)
        print(f"p. {n}: encaixe dy={dy} dx={dx}; tinta que sumiu na beirada {beirada} pontos; "
              f"dentro da página {len(dentro)} manchas {dentro[:6]}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4].split(",")])
