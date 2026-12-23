"""Monta o print de um erro, no jeito do modelo do girar: titulo, uma linha com o livro e as paginas,
uma faixa laranja "EDITADO" (o PDF que vai para o Kaique) e uma faixa azul "ORIGINAL" (o scan), com as
mesmas paginas na mesma ordem, e o que olhar circulado em vermelho na faixa do editado.
So le os PDFs. Uso: prints.py <config.json> <saida.png>
config: {"titulo", "linha", "livro", "altura", "colunas": [{"ed": n, "or": m, "rotulo", "circ": [[cx,cy,rx,ry], ...],
         "recorte": [x0,y0,x1,y1] (fracao da pagina, opcional)}], "so_editado": false, "frase_ed", "frase_or"}"""
import sys, json
import fitz
from PIL import Image, ImageDraw
from livros import LIVROS
from montar import render, fonte

cfg = json.load(open(sys.argv[1], encoding="utf-8"))
L = LIVROS[cfg["livro"]]
de, do = fitz.open(L["editado"]), fitz.open(L["original"])
alt = cfg.get("altura", 520)
LAR, AZUL, VERM = (230, 120, 20), (40, 90, 200), (220, 0, 0)

def pagina(doc, n, rec, circ):
    a = alt if not rec else int(alt / (rec[3] - rec[1]))
    im = render(doc, n, a)
    W, H = im.size
    d = ImageDraw.Draw(im)
    for cx, cy, rx, ry in circ or []:
        for k in range(4):
            d.ellipse([(cx - rx) * W - k, (cy - ry) * H - k, (cx + rx) * W + k, (cy + ry) * H + k], outline=VERM)
    if rec:
        im = im.crop((int(rec[0] * W), int(rec[1] * H), int(rec[2] * W), int(rec[3] * H)))
    return im

cols = cfg["colunas"]
faixas = [("EDITADO — o PDF que vai para o Kaique", LAR, "ed", cfg.get("frase_ed", ""))]
if not cfg.get("so_editado"):
    faixas.append(("ORIGINAL — a mesma página no scan", AZUL, "or", cfg.get("frase_or", "")))
imgs = {}
for f in faixas:
    imgs[f[2]] = [pagina(de if f[2] == "ed" else do, c[f[2]], c.get("recorte"), c.get("circ") if f[2] == "ed" else c.get("circ_or")) for c in cols]
largs = [max(imgs[k][i].width for k in imgs) for i in range(len(cols))]
M, TOPO, CAB = 16, 110, 74
W = sum(largs) + M * (len(cols) + 1)
hfaixa = max(im.height for k in imgs for im in imgs[k]) + CAB + 34
H = TOPO + hfaixa * len(faixas) + M
medir = ImageDraw.Draw(Image.new("RGB", (10, 10)))
larg_txt = max([medir.textlength(cfg["titulo"], font=fonte(34)), medir.textlength(cfg["linha"], font=fonte(22))]
               + [medir.textlength(f[3], font=fonte(20)) for f in faixas]) + 2 * M
tela = Image.new("RGB", (int(max(W, 900, larg_txt)), H), (255, 255, 255))
d = ImageDraw.Draw(tela)
d.text((M, 10), cfg["titulo"], fill=(0, 0, 0), font=fonte(34))
d.text((M, 58), cfg["linha"], fill=(60, 60, 60), font=fonte(22))
y = TOPO
for titulo, cor, k, frase in faixas:
    d.rectangle([0, y, tela.width, y + 40], fill=cor)
    d.text((M, y + 6), titulo, fill=(255, 255, 255), font=fonte(26))
    d.text((M, y + 44), frase, fill=(0, 0, 0), font=fonte(20))
    x = M
    for i, c in enumerate(cols):
        im = imgs[k][i]
        rot = c.get("rotulo_" + k, c["rotulo"] if k == "ed" else f"original p.{c['or']}")
        d.text((x, y + CAB), rot, fill=VERM if (k == "ed" and c.get("vermelho")) else (0, 0, 0), font=fonte(20))
        tela.paste(im, (x, y + CAB + 28))
        d.rectangle([x - 1, y + CAB + 27, x + im.width, y + CAB + 28 + im.height], outline=(120, 120, 120))
        x += largs[i] + M
    y += hfaixa
tela.save(sys.argv[2])
