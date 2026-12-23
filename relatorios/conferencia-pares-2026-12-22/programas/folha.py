"""Conferente (22/12/2026): uma folha de imagens com paginas escolhidas de um ou mais arquivos, cada uma com o
nome do arquivo e o numero da pagina no PDF em cima. So le os livros; grava so a imagem pedida.

Uso: python folha.py SAIDA.png LARGURA COLUNAS [--corte y0:y1] ID:pags [ID:pags ...]
  pags: "1-12" ou "3,5,9" ou "1-4,200-203"; --corte 0:0.2 = so a faixa de cima (fracao da altura).
"""
import sys, pymupdf
from PIL import Image, ImageDraw, ImageFont
from ficha import caminhos

def paginas(s):
    out = []
    for parte in s.split(","):
        if "-" in parte:
            a, b = parte.split("-"); out += range(int(a), int(b) + 1)
        else:
            out.append(int(parte))
    return out

def main():
    args = sys.argv[1:]
    saida, larg, cols = args[0], int(args[1]), int(args[2])
    corte = (0.0, 1.0)
    resto = args[3:]
    if resto and resto[0] == "--corte":
        a, b = resto[1].split(":"); corte = (float(a), float(b)); resto = resto[2:]
    c = caminhos()
    fonte = ImageFont.truetype("arial.ttf", 22)
    figs = []
    for item in resto:
        ident, ps = item.split(":", 1)
        d = pymupdf.open(c[ident])
        for p in paginas(ps):
            if p < 1 or p > d.page_count:
                continue
            pg = d[p - 1]
            r = pg.rect
            clip = pymupdf.Rect(r.x0, r.y0 + corte[0] * r.height, r.x1, r.y0 + corte[1] * r.height)
            z = larg / r.width
            pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip)
            im = Image.frombytes("RGB" if pix.n < 4 else "RGBA", (pix.width, pix.height), pix.samples).convert("RGB")
            if pix.n == 1:
                im = Image.frombytes("L", (pix.width, pix.height), pix.samples).convert("RGB")
            cab = Image.new("RGB", (im.width, 30), "white")
            ImageDraw.Draw(cab).text((4, 3), f"{ident}  p.{p}", fill="black", font=fonte)
            f = Image.new("RGB", (im.width, im.height + 30), "white"); f.paste(cab, (0, 0)); f.paste(im, (0, 30))
            figs.append(f)
    if not figs:
        print("nada"); return
    w = max(f.width for f in figs) + 8
    linhas = [figs[i:i + cols] for i in range(0, len(figs), cols)]
    alturas = [max(f.height for f in l) + 8 for l in linhas]
    tela = Image.new("RGB", (w * cols, sum(alturas)), (200, 200, 200))
    y = 0
    for l, h in zip(linhas, alturas):
        for k, f in enumerate(l):
            tela.paste(f, (k * w + 4, y + 4))
        y += h
    tela.save(saida)
    print(saida, tela.size)

main()
