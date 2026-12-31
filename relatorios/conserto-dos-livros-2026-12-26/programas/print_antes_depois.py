"""O print de antes e depois de um tipo de conserto, no modelo do girar (CLAUDE.md, seção 10): três faixas com as mesmas
páginas na mesma ordem: azul o original, laranja o PDF de antes, verde o PDF de agora; o que olhar, circulado em vermelho.

Uso: python print_antes_depois.py <caso.json>
caso: {"saida": prints/x.png, "titulo", "linha": livro, páginas e o que foi feito, "original", "antes", "agora", "mapa" (json do PDF
de agora), "tiradas": [páginas de antes], "paginas": [números do PDF de antes], "frases": [azul, laranja, verde],
"mesma_escala": true (para o caso de tamanho da página), "altura": pontos de cada página (de fábrica 520), "pedaco": [x0,y0,x1,y1] em fração da página (mostra só o pedaço, ampliado),
"circulos": {"<página>": [x0,y0,x1,y1]} em fração da página de antes; sem isso, o círculo vai onde o antes e o agora diferem;
(pode ser uma lista de caixas); "circulos_agora": o mesmo, só para a faixa verde;
"circulos_original": o mesmo, em fração da página do scan (sem isso, o lugar é achado pela imagem)}
O lugar no original é achado comparando a imagem (matchTemplate): por isso eu abro cada print antes de usar.
"""
import json
import sys

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

c = json.load(open(sys.argv[1], encoding="utf-8"))
orig, antes, agora = fitz.open(c["original"]), fitz.open(c["antes"]), fitz.open(c["agora"])
mapa = json.load(open(c["mapa"], encoding="utf-8"))
tir = c.get("tiradas", [])
resto = [n for n in range(1, len(antes) + 1) if n not in tir]
H, DPI = c.get("altura", 520), 100
ped = c.get("pedaco")
F = lambda t, neg=True: ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf" if neg else r"C:\Windows\Fonts\arial.ttf", t)


def img(doc, i, clip=None):
    p = doc[i].get_pixmap(dpi=DPI, clip=clip, colorspace=fitz.csRGB)
    return np.frombuffer(p.samples, np.uint8).reshape(p.h, p.w, 3).copy()


def juntar(cxs, perto=30):
    """Junta as caixas perto umas das outras, para um círculo por defeito."""
    cxs = [list(b) for b in cxs]
    mudou = True
    while mudou:
        mudou = False
        for i in range(len(cxs)):
            for j in range(i + 1, len(cxs)):
                a, b = cxs[i], cxs[j]
                if a[0] - perto < b[2] and b[0] - perto < a[2] and a[1] - perto < b[3] and b[1] - perto < a[3]:
                    cxs[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    del cxs[j]
                    mudou = True
                    break
            if mudou:
                break
    return cxs


def em_pontos(q, im):
    """As caixas do caso (fração da página; uma ou uma lista) em pontos da imagem."""
    q = q if not q or isinstance(q[0], list) else [q]
    return [[u[0] * im.shape[1], u[1] * im.shape[0], u[2] * im.shape[1], u[3] * im.shape[0]] for u in q]


cols = []
for n in c["paginas"]:
    k = resto.index(n) if n in resto else None
    a = img(antes, n - 1)
    g = img(agora, k) if k is not None else None
    if k is not None:
        folha, metade = mapa[k][1], mapa[k][2]
    else:
        folha, metade = c["folhas"][str(n)]
    r = orig[folha - 1].rect
    clip = {"esquerda": fitz.Rect(r.x0, r.y0, r.x0 + r.width * .53, r.y1), "direita": fitz.Rect(r.x0 + r.width * .47, r.y0, r.x1, r.y1)}.get(metade)
    if str(n) in c.get("metades", {}):
        clip = {"esquerda": fitz.Rect(r.x0, r.y0, r.x0 + r.width * .53, r.y1), "direita": fitz.Rect(r.x0 + r.width * .47, r.y0, r.x1, r.y1)}[c["metades"][str(n)]]
    o = img(orig, folha - 1, clip)
    boxes = []
    if str(n) in c.get("circulos", {}):
        boxes = em_pontos(c["circulos"][str(n)], a)
    elif g is not None and g.shape == a.shape:
        # tinta de uma sem tinta por perto (6 pontos) na outra: o texto anda 0,1 a 0,2 mm e isso não é diferença
        ta, tg = ((cv2.cvtColor(v, cv2.COLOR_RGB2GRAY) < 150).astype(np.uint8) for v in (a, g))
        perto = np.ones((13, 13), np.uint8)
        d = ((ta & (1 - cv2.dilate(tg, perto))) | (tg & (1 - cv2.dilate(ta, perto)))).astype(np.uint8)
        d = cv2.dilate(d, np.ones((9, 9), np.uint8))
        nn, _, e, _ = cv2.connectedComponentsWithStats(d)
        boxes = juntar([[e[i][0], e[i][1], e[i][0] + e[i][2], e[i][1] + e[i][3]] for i in range(1, nn) if e[i][4] > 150])[:4]
    # onde a página de antes está no original
    ga, go = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), cv2.cvtColor(o, cv2.COLOR_RGB2GRAY)
    y0, y1, x0, x1 = (int(v) for v in (.3 * a.shape[0], .6 * a.shape[0], .25 * a.shape[1], .75 * a.shape[1]))
    m = cv2.GaussianBlur(255 - ga[y0:y1, x0:x1], (5, 5), 0)
    des = None
    if m.std() > 5 and m.shape[0] < go.shape[0] and m.shape[1] < go.shape[1]:
        _, nota, _, (mx, my) = cv2.minMaxLoc(cv2.matchTemplate(cv2.GaussianBlur(255 - go, (5, 5), 0), m, cv2.TM_CCOEFF_NORMED))
        des = (mx - x0, my - y0)
    cols.append((n, k, o, a, g, boxes, des))


HMAX = max(x.shape[0] for col in cols for x in col[2:5] if x is not None)


def pronta(im, boxes, dx=0, dy=0, vazio=None):
    if im is None:
        L = int(H * .68)
        t = Image.new("RGB", (L, H), "#eeeeee")
        ImageDraw.Draw(t).text((L // 2, H // 2), vazio or "saiu do livro", fill="#666666", font=F(20), anchor="mm")
        return t
    t = Image.fromarray(im)
    x = y = 0
    if ped:
        x, y = max(0, int(ped[0] * t.width)), max(0, int(ped[1] * t.height))
        t = t.crop((x, y, int(ped[2] * t.width), int(ped[3] * t.height)))
    z = H / (HMAX if c.get("mesma_escala") else t.height)
    t = t.resize((max(1, int(t.width * z)), max(1, int(t.height * z))), Image.LANCZOS)
    d = ImageDraw.Draw(t)
    d.rectangle((0, 0, t.width - 1, t.height - 1), outline="#999999")
    for b in boxes:
        q = [(b[0] + dx - x) * z - 9, (b[1] + dy - y) * z - 9, (b[2] + dx - x) * z + 9, (b[3] + dy - y) * z + 9]
        q = [max(1, q[0]), max(1, q[1]), min(t.width - 2, q[2]), min(t.height - 2, q[3])]
        if q[2] > q[0] and q[3] > q[1]:
            d.rounded_rectangle(q, radius=14, outline="red", width=3)
    return t


faixas = []
for tit, cor, qual in (("ORIGINAL (o scan)", "#1f5fbf", 2), ("ANTES", "#d9730d", 3), ("AGORA", "#1e8449", 4)):
    figs = []
    for col in cols:
        n, k, boxes, des = col[0], col[1], col[5], col[6]
        if qual == 2 and str(n) in c.get("circulos_original", {}):
            t = pronta(col[2], em_pontos(c["circulos_original"][str(n)], col[2]))
        elif qual == 2:
            t = pronta(col[2], boxes if des else [], *(des or (0, 0)))
        elif qual == 4 and str(n) in c.get("circulos_agora", {}) and col[4] is not None:
            t = pronta(col[4], em_pontos(c["circulos_agora"][str(n)], col[4]))
        else:
            t = pronta(col[qual], boxes)
        nome = f"página {n}" if qual != 4 or k is None or k + 1 == n else f"página {k + 1} (era a {n})"
        figs.append((nome, t))
    faixas.append((tit, cor, c["frases"][len(faixas)], figs))
L = max(sum(t.width + 14 for _, t in f[3]) for f in faixas) + 14
L = max(L, 900)
out = Image.new("RGB", (L, 84 + len(faixas) * (H + 92)), "white")
d = ImageDraw.Draw(out)
d.text((14, 10), c["titulo"], fill="black", font=F(24))
d.text((14, 46), c["linha"], fill="#333333", font=F(16, False))
y = 84
for tit, cor, frase, figs in faixas:
    d.rectangle((0, y, L, y + 34), fill=cor)
    d.text((14, y + 5), tit, fill="white", font=F(21))
    d.text((14 + d.textlength(tit, font=F(21)) + 16, y + 9), frase, fill="white", font=F(16, False))
    x = 14
    for nome, t in figs:
        d.text((x, y + 40), nome, fill="red", font=F(16))
        out.paste(t, (x, y + 62))
        x += t.width + 14
    y += H + 92
out.save(c["saida"])
print(c["saida"], out.size)
