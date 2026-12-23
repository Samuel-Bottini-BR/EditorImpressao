"""Conferente (22/12/2026): monta a imagem de prova de um furo: uma faixa de titulo, uma frase do que olhar e os
pedacos de pagina lado a lado, cada um com o arquivo, a pagina e uma legenda. Cada pedaco e tirado na resolucao em
que foi escaneado e depois posto na mesma largura (o que tem menos pontos aparece mais borrado, como sairia).
So le os livros; grava so a imagem pedida.
Uso: python prova.py SAIDA.png LARGURA "TITULO" "FRASE" "ID|pag|x0:y0:x1:y1|legenda" [...]"""
import sys, textwrap, pymupdf
from PIL import Image, ImageDraw, ImageFont
from ficha import caminhos
c = caminhos()
saida, larg, titulo, frase = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
f_t, f_f, f_l = (ImageFont.truetype("arialbd.ttf", 34), ImageFont.truetype("arial.ttf", 24), ImageFont.truetype("arial.ttf", 22))
paineis = []
for item in sys.argv[5:]:
    ident, p, cx, leg = item.split("|")
    x0, y0, x1, y1 = (float(v) for v in cx.split(":"))
    pg = pymupdf.open(c[ident])[int(p) - 1]
    imgs = pg.get_images(full=True)
    z = 2.0
    if imgs:
        x = max(imgs, key=lambda t: t[2] * t[3]); bb = pg.get_image_bbox(x); z = x[2] / bb.width
    r = pg.rect
    clip = pymupdf.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width, r.y0 + y1 * r.height)
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip, colorspace=pymupdf.csRGB)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    im = im.resize((larg, max(1, round(im.height * larg / im.width))), Image.LANCZOS)
    linhas = textwrap.wrap(f"{ident}, página {p} do arquivo — {leg}", 48)
    cab = 10 + 28 * len(linhas)
    f = Image.new("RGB", (larg, im.height + cab), "white"); d = ImageDraw.Draw(f)
    for k, l in enumerate(linhas):
        d.text((6, 5 + 28 * k), l, fill="black", font=f_l)
    f.paste(im, (0, cab)); paineis.append(f)
W = sum(p.width for p in paineis) + 20 * (len(paineis) + 1)
fr = textwrap.wrap(frase, max(40, W // 13))
topo = 70 + 32 * len(fr)
H = topo + max(p.height for p in paineis) + 20
t = Image.new("RGB", (W, H), (230, 230, 230)); d = ImageDraw.Draw(t)
d.rectangle([0, 0, W, 56], fill=(200, 40, 40)); d.text((16, 10), titulo, fill="white", font=f_t)
for k, l in enumerate(fr):
    d.text((16, 64 + 32 * k), l, fill="black", font=f_f)
x = 20
for p in paineis:
    t.paste(p, (x, topo)); d.rectangle([x - 2, topo - 2, x + p.width + 1, topo + p.height + 1], outline=(200, 40, 40), width=3); x += p.width + 20
t.save(saida); print(saida, t.size)
