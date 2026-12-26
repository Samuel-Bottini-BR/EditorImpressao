"""Para olhar cada folha do impresso: a imagem das duas paginas, com um numero vermelho em cada palavra que nao bateu com o
digitado (azul: so acento, maiuscula ou pontuacao), e embaixo a lista 'numero: impresso lido | digitado'.
Uso: marcar.py <saida.json> <pasta das metades> <pasta de saida> <folha ini> <folha fim>"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from listar import grupos
from pequenas import letras, pontos, antiga, pares
from comparar import pagina_do_livro
from ligar_paginas import ligacao

E = .335         # as metades estao em 2x
D = json.load(open(sys.argv[1], encoding="utf-8")); A, B = D["A"], D["B"]
met, dest, ini, fim = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); os.makedirs(dest, exist_ok=True)
F = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 14); FN = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 14)
marcas = {}      # metade -> [(caixa, texto, cor)]
for a, b, c, d in grupos(D):
    if a == 0: continue
    q = A[a] if b > a else A[a-1]
    ant = B[c-1]["bruto"] if c else ""; dep = B[d]["bruto"] if d < len(B) else ""
    marcas.setdefault(q["m"], []).append((q["cx"], ("" if b > a else "(depois) ")+" ".join(x["bruto"] for x in A[a:b])[:60]+" | "+ant+" ["+" ".join(x["bruto"] for x in B[c:d])[:80]+"] "+dep, (220, 0, 0)))
for i, a, b in pares(D):
    la, lb = letras(a["t"]), letras(b["t"])
    if (la != lb and not (la.lower() != lb.lower() and antiga(la.lower(), lb.lower()))) or pontos(a["bruto"]) != pontos(b["bruto"]):
        marcas.setdefault(a["m"], []).append((a["cx"], a["bruto"]+" | "+b["bruto"], (0, 60, 220)))
lig = ligacao(D)
for f in range(ini, fim+1):
    partes, lista, n = [], [], 0
    for lado in "ed":
        m = f"f{f:03d}{lado}"; im = Image.open(os.path.join(met, m+".png")).convert("RGB")
        im = im.resize((int(im.width*E), int(im.height*E)), Image.LANCZOS); dr = ImageDraw.Draw(im)
        pg = pagina_do_livro(m); lista.append((f"-- p.{pg} (digitado {lig.get(pg, ('-','-'))[0]}-{lig.get(pg, ('-','-'))[1]})", (0, 0, 0)))
        for cx, t, cor in sorted(marcas.get(m, []), key=lambda k: (k[0][1]//30, k[0][0])):
            n += 1; x, y, w, h = [v*E for v in cx]
            dr.line((x, y+h+2, x+w, y+h+2), fill=cor, width=2); dr.text((x-4, y-9), str(n), fill=cor, font=FN)
            lista.append((f"{n}: {t}", cor))
        ps = [x["cx"] for x in A if x["m"] == m]
        if ps:                               # so a mancha do texto, com folga
            x0 = min(p[0] for p in ps)*E-14; x1 = max(p[0]+p[2] for p in ps)*E+14
            y0 = min(p[1] for p in ps)*E-34; y1 = max(p[1]+p[3] for p in ps)*E+30
            partes.append(im.crop((int(max(0, x0)), int(max(0, y0)), int(min(im.width, x1)), int(min(im.height, y1)))))
        else: partes.append(im.crop((0, 0, im.width, im.height)).resize((im.width//3, im.height//3)))
    larg = sum(p.width for p in partes); alt = max(p.height for p in partes); lin = (len(lista)+1)//2
    q = Image.new("RGB", (larg, alt + lin*17 + 8), "white"); x = 0
    for p in partes: q.paste(p, (x, 0)); x += p.width
    dr = ImageDraw.Draw(q)
    for k, (t, cor) in enumerate(lista): dr.text((6 + (k//lin)*larg//2, alt + 4 + (k % lin)*17), t[:95], fill=cor, font=F)
    q.save(os.path.join(dest, f"m{f:03d}.png"))
