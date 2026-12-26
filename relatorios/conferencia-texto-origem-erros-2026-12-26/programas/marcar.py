"""Para olhar cada folha do impresso: a imagem das duas paginas, com um numero vermelho em cada lugar que nao bateu com o
digitado (azul: so acento, maiuscula ou pontuacao). A lista 'numero: impresso lido | digitado' sai na tela.
Uso: marcar.py <rascunho> <folha ini> <folha fim>   (rascunho com met/, dif.json, dif_v1.json...; grava em rascunho/mar)
(Da conferencia das Filosofias; mudou: junta as quatro leituras e procura nas notas do digitado o trecho que falta no corpo.)"""
import glob, json, sys, os
from PIL import Image, ImageDraw, ImageFont
from juntar import juntar
from pequenas import pequenas
from comparar import pagina_do_livro
from ligar_paginas import ligacao
sys.stdout.reconfigure(encoding="utf-8")
E = .36         # as metades estao em 2x
S, ini, fim = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); cam = [S+"/dif.json"] + sorted(glob.glob(S+"/dif_v*.json"))
os.makedirs(S+"/mar", exist_ok=True)
FN = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 14)
D, G = juntar(cam); A, B = D["A"], D["B"]; _, P, _ = pequenas(cam)
marcas = {}
for a, b, c, d, nota in G:
    if a == 0: continue
    q = A[a] if b > a else A[a-1]
    ant = B[c-1]["bruto"] if c else ""; dep = B[d]["bruto"] if d < len(B) else ""
    t = ("" if b > a else "(depois) ")+" ".join(x["bruto"] for x in A[a:b])
    if len(t) > 170: t = t[:85] + f" ...({b-a} palavras)... " + t[-60:]
    marcas.setdefault(q["m"], []).append((q["cx"], t+" | "+ant+" ["+" ".join(x["bruto"] for x in B[c:d])[:200]+"] "+dep+(f"  <NOTA {nota[0]}, d.{nota[1]}, {nota[2]}>" if nota else ""), (220, 0, 0)))
for j, a, b, tipo in P: marcas.setdefault(a["m"], []).append((a["cx"], "~ "+a["bruto"]+" | "+b["bruto"], (0, 60, 220)))
lig = ligacao(D)
for f in range(ini, fim+1):
    partes, n = [], 0
    for lado in "ed":
        m = f"f{f:03d}{lado}"; im = Image.open(os.path.join(S, "met", m+".png")).convert("RGB")
        im = im.resize((int(im.width*E), int(im.height*E)), Image.LANCZOS); dr = ImageDraw.Draw(im)
        pg = pagina_do_livro(m); print(f"-- p.{pg} (digitado {lig.get(pg, ('-','-'))[0]}-{lig.get(pg, ('-','-'))[1]})")
        for cx, t, cor in sorted(marcas.get(m, []), key=lambda k: (k[0][1]//30, k[0][0])):
            n += 1; x, y, w, h = [v*E for v in cx]
            dr.line((x, y+h+2, x+w, y+h+2), fill=cor, width=2); dr.text((x-4, y-9), str(n), fill=cor, font=FN); print(f"{n}: {t}")
        ps = [x["cx"] for x in A if x["m"] == m]
        if ps:                               # so a mancha do texto, com folga
            x0 = min(p[0] for p in ps)*E-10; x1 = max(p[0]+p[2] for p in ps)*E+10
            y0 = min(p[1] for p in ps)*E-20; y1 = max(p[1]+p[3] for p in ps)*E+16
            partes.append(im.crop((int(max(0, x0)), int(max(0, y0)), int(min(im.width, x1)), int(min(im.height, y1)))))
        else: partes.append(im.resize((im.width//3, im.height//3)))
    q = Image.new("RGB", (sum(p.width for p in partes), max(p.height for p in partes)), "white"); x = 0
    for p in partes: q.paste(p, (x, 0)); x += p.width
    q.save(f"{S}/mar/m{f:03d}.png")
