"""Conferente (22/12/2026): o mesmo pedaco de pagina de varios arquivos, cada um na resolucao em que foi
escaneado (um ponto da imagem = um ponto do recorte), lado a lado, para comparar a nitidez de verdade.
So le os livros; grava so a imagem pedida.
Uso: python recorte_nativo.py SAIDA.png x0:y0:x1:y1 ID:pag [ID:pag ...]   (fracoes da pagina)"""
import sys, pymupdf
from PIL import Image, ImageDraw, ImageFont
from ficha import caminhos
c = caminhos()
saida, caixa = sys.argv[1], [float(v) for v in sys.argv[2].split(":")]
fonte = ImageFont.truetype("arial.ttf", 20)
figs = []
for item in sys.argv[3:]:
    ident, p = item.split(":"); d = pymupdf.open(c[ident]); pg = d[int(p) - 1]
    x = max(pg.get_images(full=True), key=lambda t: t[2] * t[3])
    bb = pg.get_image_bbox(x); z = x[2] / bb.width
    r = pg.rect
    clip = pymupdf.Rect(r.x0 + caixa[0] * r.width, r.y0 + caixa[1] * r.height, r.x0 + caixa[2] * r.width, r.y0 + caixa[3] * r.height)
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=clip)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples) if pix.n == 3 else Image.frombytes("L", (pix.width, pix.height), pix.samples).convert("RGB")
    f = Image.new("RGB", (max(im.width, 330), im.height + 28), "white"); f.paste(im, (0, 28))
    ImageDraw.Draw(f).text((4, 3), f"{ident} p.{p}  (imagem {x[2]}x{x[3]})", fill="black", font=fonte)
    figs.append(f)
w = sum(f.width for f in figs) + 10 * len(figs); h = max(f.height for f in figs)
t = Image.new("RGB", (w, h), (200, 200, 200)); xx = 0
for f in figs:
    t.paste(f, (xx, 0)); xx += f.width + 10
t.save(saida); print(saida, t.size)
