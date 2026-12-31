"""Print de um defeito em faixas, no modelo do girar (continuação 3): a mesma página no original, no PDF de um jeito e no de outro.
Uso: python print_faixas.py <saida.png> "<título>" "<rótulo>|<pdf>|<páginas: 8,9>|<cor: cinza, laranja ou verde>|<x0,y0,x1,y1 do círculo, 0-1>" ...
O círculo (vermelho) é em fração da faixa montada; vazio = sem círculo. Só lê os PDFs."""
import sys
import fitz
from PIL import Image, ImageDraw, ImageFont

CORES = {"cinza": (90, 90, 90), "laranja": (200, 100, 0), "verde": (20, 130, 60)}
F1, F2 = ImageFont.truetype("arialbd.ttf", 30), ImageFont.truetype("arialbd.ttf", 24)
ALT = 900
faixas = []
for v in sys.argv[3:]:
    rot, arq, pags, cor, circ = v.split("|")
    doc, ims = fitz.open(arq), []
    for p in pags.split(","):
        x = doc[int(p) - 1].get_pixmap(dpi=130)
        im = Image.frombytes("RGB", (x.width, x.height), x.samples)
        ims.append(im.resize((round(im.width * ALT / im.height), ALT)))
    larg = sum(i.width + 6 for i in ims) + 6
    fx = Image.new("RGB", (max(larg, 560), ALT + 62), CORES[cor])
    d = ImageDraw.Draw(fx)
    d.text((10, 14), rot, font=F2, fill="white")
    x = 6
    for i in ims:
        fx.paste(i, (x, 56)); x += i.width + 6
    if circ:
        a = [float(t) for t in circ.split(",")]
        d.ellipse((a[0] * larg, 56 + a[1] * ALT, a[2] * larg, 56 + a[3] * ALT), outline=(220, 0, 0), width=5)
    faixas.append(fx)
W = max(sum(f.width + 16 for f in faixas), 900)
tela = Image.new("RGB", (W, ALT + 130), "white")
while F1.getlength(sys.argv[2]) > W - 20 and F1.size > 14:      # o título inteiro cabe na largura
    F1 = ImageFont.truetype("arialbd.ttf", F1.size - 1)
ImageDraw.Draw(tela).text((10, 12), sys.argv[2], font=F1, fill="black")
x = 0
for f in faixas:
    tela.paste(f, (x, 60)); x += f.width + 16
tela.save(sys.argv[1]); print(sys.argv[1], tela.size)
