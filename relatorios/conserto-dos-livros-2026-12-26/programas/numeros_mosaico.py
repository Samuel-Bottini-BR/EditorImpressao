"""Mosaico dos números impressos: de cada página do PDF editado, o pedaço do pé (ou do alto) onde fica o número, com o
número da página do PDF ao lado, em sequência, para eu LER a numeração de olho quando o Tesseract não lê
(numeracao.py leu 36 de 407 no "A sabedoria do ser e do nada": número miúdo e claro entre travessões).

Uso: python numeros_mosaico.py <pdf> <saida-prefixo> [pe|alto|faixa|cantos] [x0 x1]   ("cantos": a linha do cabeçalho,
só os dois cantos, onde fica o número nos livros com o número no alto)   (x0 x1: a faixa da largura, em frações;
de fábrica 0.3 0.7, o meio, onde fica o número do pé)
Grava <saida-prefixo>-NN.png, 120 páginas por imagem. Só lê o PDF. Continuação de 24/12.
"""
import sys
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def main():
    pdf, saida = sys.argv[1], sys.argv[2]
    onde = sys.argv[3] if len(sys.argv) > 3 else "pe"
    x0, x1 = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.3, 0.7)
    doc = fitz.open(pdf)
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 14)
    cels = []
    for i in range(doc.page_count):
        pix = doc[i].get_pixmap(dpi=110, colorspace=fitz.csGRAY)
        img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
        h, w = img.shape
        faixa = img[int(h * 0.82):, int(w * x0):int(w * x1)] if onde == "pe" else img[:int(h * (0.25 if onde == "cantos" else 0.15)), int(w * x0):int(w * x1)]  # "faixa": ver abaixo; "cantos": até 25%, porque a margem de cima das Margens iguais desce o cabeçalho a ~15%
        # a última (ou a primeira) linha com tinta da faixa: é onde o número fica
        tinta = (faixa < 128).sum(axis=1) > 0
        ys = np.where(tinta)[0]
        if onde == "faixa":
            # a faixa fixa do alto (0 a 8% da altura), sem procurar linha: o cabeçalho com o número, inteiro
            pedaco = img[:int(h * 0.08), int(w * x0):int(w * x1)]
        elif len(ys):
            y = ys[-1] if onde == "pe" else ys[0]
            if onde == "pe":
                a, b = max(0, y - 22), min(faixa.shape[0], y + 6)
            else:
                a, b = max(0, y - 4), min(faixa.shape[0], y + 24)
            pedaco = faixa[a:b]
        else:
            pedaco = np.full((28, faixa.shape[1]), 255, np.uint8)
        if onde == "cantos" and len(ys):
            # continuação 2 (24/12): o número no canto de fora do cabeçalho (à esquerda nas páginas pares, à direita nas
            # ímpares): só os dois cantos da linha do cabeçalho, lado a lado, para o número sair grande
            k = int(faixa.shape[1] * 0.2)
            pedaco = np.hstack([pedaco[:, :k], np.full((pedaco.shape[0], 6), 128, np.uint8), pedaco[:, -k:]])
        im = Image.fromarray(pedaco).resize((200, 30))
        cel = Image.new("L", (250, 32), 255)
        cel.paste(im, (48, 1))
        ImageDraw.Draw(cel).text((2, 8), str(i + 1), fill=0, font=fonte)
        cels.append(cel)
    por = 120
    for k in range(0, len(cels), por):
        g = cels[k:k + por]
        col = 4
        mos = Image.new("L", (col * 254, ((len(g) + col - 1) // col) * 33), 128)
        for j, c in enumerate(g):
            mos.paste(c, ((j // ((len(g) + col - 1) // col)) * 254, (j % ((len(g) + col - 1) // col)) * 33))
        mos.save(f"{saida}-{k // por + 1:02d}.png")
        print(f"{saida}-{k // por + 1:02d}.png")


if __name__ == "__main__":
    main()
