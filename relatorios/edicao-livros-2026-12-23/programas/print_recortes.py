"""Print em faixas empilhadas (modelo do girar) com o mesmo pedaço da página em cada faixa, de imagem ou de PDF.
Uso: python print_recortes.py <saida.png> "<título>" "<linha: livro, página, caminho>" "<rótulo>|<arq.png ou arq.pdf#pág>|<cor>|<x0,y0,x1,y1>|<círculos>" ...
cor: cinza, azul, laranja ou verde. O pedaço é em fração da página (vazio = inteira); círculos "x0,y0,x1,y1;..." em fração do
pedaço. Só lê os arquivos. Seguro mudar: tamanhos e cores."""
import sys
import fitz
from PIL import Image, ImageDraw, ImageFont

CORES = {"cinza": (90, 90, 90), "laranja": (200, 100, 0), "verde": (20, 130, 60), "azul": (30, 90, 170)}
F = lambda t: ImageFont.truetype("arialbd.ttf", t)
W = 1500


def imagem(arq):
    if "#" not in arq:
        return Image.open(arq).convert("RGB")
    a, p = arq.rsplit("#", 1)
    x = fitz.open(a)[int(p) - 1].get_pixmap(dpi=200, colorspace=fitz.csRGB)
    return Image.frombytes("RGB", (x.width, x.height), x.samples)


def cabe(texto, larg, t):
    while F(t).getlength(texto) > larg and t > 12:
        t -= 1
    return F(t)


faixas = []
for v in sys.argv[4:]:
    rot, arq, cor, corte, circ = v.split("|")
    im = imagem(arq)
    if corte:
        c = [float(t) for t in corte.split(",")]
        im = im.crop((int(c[0] * im.width), int(c[1] * im.height), int(c[2] * im.width), int(c[3] * im.height)))
    im = im.resize((W - 16, round(im.height * (W - 16) / im.width)), Image.LANCZOS)
    fx = Image.new("RGB", (W, im.height + 62), CORES[cor])
    fx.paste(im, (8, 52))
    d = ImageDraw.Draw(fx)
    d.text((12, 10), rot, font=cabe(rot, W - 24, 28), fill="white")
    for z in filter(None, circ.split(";")):
        a = [float(t) for t in z.split(",")]
        d.ellipse((8 + a[0] * im.width, 52 + a[1] * im.height, 8 + a[2] * im.width, 52 + a[3] * im.height), outline=(220, 0, 0), width=6)
    faixas.append(fx)
t = Image.new("RGB", (W, 104 + sum(f.height + 12 for f in faixas)), "white")
d = ImageDraw.Draw(t)
d.text((8, 8), sys.argv[2], font=cabe(sys.argv[2], W - 16, 36), fill="black")
d.text((8, 60), sys.argv[3], font=cabe(sys.argv[3], W - 16, 24), fill="black")
y = 104
for f in faixas:
    t.paste(f, (0, y)); y += f.height + 12
t.save(sys.argv[1]); print(sys.argv[1], t.size)
