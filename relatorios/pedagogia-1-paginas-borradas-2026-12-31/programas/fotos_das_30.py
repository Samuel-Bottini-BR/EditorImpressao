"""Monta, para cada página em cinza, a imagem de prova: a foto do livro, o PDF de hoje e o PDF novo lado a lado, com o pior
pedaço (o mais borrado da foto) de perto em cima e a página inteira embaixo; o círculo vermelho mostra de onde ele veio.

Uso: python fotos_das_30.py <pdf de hoje> <pdf novo> <pasta conf/desenho> <pasta de saída> <páginas do PDF, com vírgula>

As duas colunas de PDF são a página como está no arquivo, com a margem. A foto vem de `q_desenhar.py` (o mesmo corte e o
mesmo giro, sem filtro) e é posta no lugar em que o programa pôs a página, achado comparando o desenho novo com o PDF novo.
O pior pedaço é o menos nítido (a maior mudança de claro para escuro entre pontos vizinhos, dividida pelo contraste) entre
os que têm texto. Só lê os PDFs. Seguro mudar: tamanhos e frases. Arriscado: a conta do lugar (as colunas deixariam de casar)."""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

MM = 300 / 25.4
LARG, ALT = int(44 * MM), int(18 * MM)        # o pedaço de perto: 44 x 18 mm
# o número impresso no pé de cada página, lido nas imagens (há páginas sem número e fotografias no meio)
IMPRESSO = {5: 9, 6: 10, 13: 17, 15: 19, 17: 21, 29: 33, 31: 35, 33: 37, 45: 49, 87: 87, 146: 144, 158: 154, 160: 156, 162: 158, 172: 168,
            174: 170, 176: 172, 178: 174, 192: 188, 196: 192, 198: 194, 204: 200, 206: 202, 208: 204, 210: 206, 212: 208, 224: 220,
            226: 222, 238: 234, 242: 238}
# o pedaço escolhido a olho (canto, em mm na página do PDF), onde a conta apontou um pedaço menos borrado que outro da mesma página
A_OLHO = {45: (22, 97), 176: (87, 121)}
CORES = [("ANTES: a foto do livro", "a letra como o livro a tem, em papel cinza", (40, 110, 220)),
         ("O PDF de hoje", "Preto e branco com a força alta", (230, 120, 20)),
         ("O PDF novo", "tons de cinza, com o papel clareado", (30, 150, 70))]


def do_pdf(doc, n: int) -> np.ndarray:
    """A página n (a partir de 1) em cinza, no número de pontos da imagem que ela carrega."""
    p = doc[n - 1]
    e = p.get_images()[0][2] / p.rect.width
    x = p.get_pixmap(matrix=fitz.Matrix(e, e), colorspace=fitz.csGRAY)
    return np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w].copy()


def pior_pedaco(foto: np.ndarray) -> tuple[int, int]:
    """O canto (x, y) do pedaço com texto menos nítido da foto."""
    g = cv2.GaussianBlur(foto, (3, 3), 0).astype(np.float32)
    dif = np.maximum(np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0)), np.abs(cv2.Sobel(g, cv2.CV_32F, 0, 1)))
    melhor = (9e9, 0, 0)
    for y in range(int(4 * MM), foto.shape[0] - ALT - int(4 * MM), int(5 * MM)):
        for x in range(int(2 * MM), foto.shape[1] - LARG - int(2 * MM) + 1, int(6 * MM)):
            q = g[y:y + ALT, x:x + LARG]
            papel, tinta = np.percentile(q, 80), np.percentile(q, 3)
            if papel - tinta < 40 or (q < (papel + tinta) / 2).mean() < 0.08:
                continue
            melhor = min(melhor, (float(np.percentile(dif[y:y + ALT, x:x + LARG], 97) / (papel - tinta)), x, y))
    return melhor[1:]


def main() -> None:
    hoje, novo = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
    des, saida = Path(sys.argv[3]), Path(sys.argv[4])
    fonte = lambda t, b="b": ImageFont.truetype(rf"C:\Windows\Fonts\segoeui{b}.ttf", t)  # noqa: E731
    for n in map(int, sys.argv[5].split(",")):
        h, v = do_pdf(hoje, n), do_pdf(novo, n)
        d = cv2.imdecode(np.fromfile(des / f"{n}-novo.png", np.uint8), 0)
        f = cv2.imdecode(np.fromfile(des / f"{n}-foto.png", np.uint8), 0)
        r = cv2.matchTemplate(v, d, cv2.TM_SQDIFF)
        _, _, (ox, oy), _ = cv2.minMaxLoc(r)
        igual = int(np.abs(v[oy:oy + d.shape[0], ox:ox + d.shape[1]].astype(int) - d).max())
        folha = np.full_like(v, 255); folha[oy:oy + f.shape[0], ox:ox + f.shape[1]] = f
        px, py = pior_pedaco(f); px += ox; py += oy
        if n in A_OLHO:
            px, py = (int(v * MM) for v in A_OLHO[n])
        L = 760
        tela = Image.new("RGB", (3 * (L + 20) + 20, 0 + 150 + 80 + int(ALT * L / LARG) + 20 + int(v.shape[0] * L / v.shape[1]) + 20), "#fafafa")
        dr = ImageDraw.Draw(tela)
        dr.text((20, 14), f"Dicionário de pedagogia, volume I: página {n} do PDF" + f" (número impresso {IMPRESSO[n]})", font=fonte(34), fill="#111")
        dr.text((20, 62), "Dividida, endireitada e cortada, como no livro. Em cima, o pedaço mais borrado, de perto; embaixo, a página "
                "inteira. O círculo mostra de onde veio o pedaço.", font=fonte(22, ""), fill="#444")
        for k, (im, (t, s, cor)) in enumerate(zip((folha, h, v), CORES)):
            x = 20 + k * (L + 20)
            dr.rectangle([x, 110, x + L, 110 + 90], fill=cor)
            dr.text((x + 12, 114), t, font=fonte(30), fill="white"); dr.text((x + 12, 158), s, font=fonte(22, ""), fill="white")
            pd = Image.fromarray(im[py:py + ALT, px:px + LARG]).resize((L, int(ALT * L / LARG)), Image.LANCZOS)
            tela.paste(pd, (x, 205))
            y1 = 205 + pd.height + 15
            e = L / im.shape[1]
            tela.paste(Image.fromarray(im).resize((L, int(im.shape[0] * e)), Image.LANCZOS), (x, y1))
            dr.rectangle([x - 1, y1 - 1, x + L, y1 + int(im.shape[0] * e)], outline=cor, width=2)
            dr.ellipse([x + px * e - 22, y1 + py * e - 14, x + (px + LARG) * e + 22, y1 + (py + ALT) * e + 14], outline=(220, 20, 20), width=4)
        tela.save(saida / f"pagina-{n:03d}.jpg", quality=88, subsampling=0)
        print(f"p. {n}: pedaço em ({px / MM:.0f}, {py / MM:.0f}) mm; o PDF novo tem o desenho da tela, diferença máxima {igual}")


main()
