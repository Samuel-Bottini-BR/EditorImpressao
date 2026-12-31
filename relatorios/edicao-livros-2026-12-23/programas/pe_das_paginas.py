"""Mosaico da última linha escrita de cada página do PDF pronto: para livros em que o número fica no pé.

Uso: python pe_das_paginas.py <pdf> <saida (sem .png)> [altura da faixa em mm, 9 por padrão]

Em cada página acha a linha mais baixa que tem tinta (ignora ponto solto: exige 1,2 mm de altura) e recorta a faixa que
termina nela, na largura toda. Cola 80 páginas por imagem, em 4 colunas, com a página do PDF ao lado. Quem olha vê na hora
a página que ficou sem número: a última linha dela é texto. Só lê o PDF. Olhe TODAS as imagens: aqui não há veredito.
"""
import sys

import fitz
import numpy as np
from PIL import Image, ImageDraw

DPI = 100
pdf, saida = sys.argv[1], sys.argv[2]
faixa = int(float(sys.argv[3] if len(sys.argv) > 3 else 9) * DPI / 25.4)
doc = fitz.open(pdf)
LARG, POR = 440, 80
for ini in range(0, len(doc), POR):
    tela = Image.new("RGB", (4 * (LARG + 50), 20 * (faixa + 4)), "gray")
    d = ImageDraw.Draw(tela)
    for k in range(ini, min(ini + POR, len(doc))):
        p = doc[k].get_pixmap(dpi=DPI, colorspace=fitz.csGRAY)
        a = np.frombuffer(p.samples, np.uint8).reshape(p.h, p.stride)[:, :p.w]
        tinta = (a < 140).sum(1) >= 2
        fim, corrida = p.h, 0
        for y in range(p.h - 1, -1, -1):
            corrida = corrida + 1 if tinta[y] else 0
            if corrida >= 5:
                fim = min(p.h, y + 5 + 4)
                break
        im = Image.fromarray(a[max(0, fim - faixa):fim]).convert("RGB")
        im = im.resize((min(LARG, im.width * LARG // 600), im.height * LARG // 600))
        x, y = ((k - ini) // 20) * (LARG + 50), ((k - ini) % 20) * (faixa + 4)
        d.rectangle((x, y, x + 46, y + faixa), fill="white")
        d.text((x + 4, y + 8), str(k + 1), fill="red", font_size=20)
        tela.paste(im, (x + 48, y))
    tela.save(f"{saida}-{ini // POR + 1:02d}.png")
    print(f"{saida}-{ini // POR + 1:02d}.png")
