"""Páginas inteiras lado a lado, livro original em cima e PDF pronto embaixo, para olhar as páginas que as medidas apontam.

Uso: python pares.py <original.pdf> <pronto.pdf> <mapa.json> <saida (sem .png)> <página do PDF> [mais páginas...]
O mapa é o da conferência: [página do PDF, folha do original, "esquerda"|"direita"|"inteira"|"branco"]. Quatro pares por
imagem. Só lê os PDFs; não dá veredito: abra todas as imagens."""
import json
import sys

import fitz
from PIL import Image, ImageDraw

orig, pronto, mapa, saida, *pags = sys.argv[1:]
o, d = fitz.open(orig), fitz.open(pronto)
m = {z[0]: z for z in json.load(open(mapa, encoding="utf-8"))}
L, A, POR = 480, 720, 4


def figura(pag, clip=None):
    r = clip or pag.rect
    p = pag.get_pixmap(matrix=fitz.Matrix(L / r.width, L / r.width), clip=clip, colorspace=fitz.csRGB)
    im = Image.frombytes("RGB", (p.w, p.h), p.samples)
    return im


pags = [int(x) for x in pags]
for i in range(0, len(pags), POR):
    grupo = pags[i:i + POR]
    tela = Image.new("RGB", (len(grupo) * (L + 8), 2 * (A + 24)), "gray")
    des = ImageDraw.Draw(tela)
    for k, n in enumerate(grupo):
        _, folha, lado = m[n][:3]
        p = o[folha - 1]
        r = p.rect
        meio = r.width / 2
        clip = {"esquerda": fitz.Rect(0, 0, meio, r.height), "direita": fitz.Rect(meio, 0, r.width, r.height)}.get(lado)
        x = k * (L + 8)
        des.text((x + 4, 2), f"livro, folha {folha} {lado}", fill="yellow", font_size=16)
        tela.paste(figura(p, clip).crop((0, 0, L, A)), (x, 22))
        des.text((x + 4, A + 26), f"PDF p. {n}", fill="yellow", font_size=16)
        tela.paste(figura(d[n - 1]).crop((0, 0, L, A)), (x, A + 46))
    nome = f"{saida}-{i // POR + 1:02d}.png"
    tela.save(nome)
    print(nome, grupo)
