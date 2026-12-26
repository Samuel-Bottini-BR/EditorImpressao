"""Monta os prints da conferencia: cada diferenca com a linha do livro impresso (faixa azul) em cima da mesma linha do
texto digitado (faixa laranja), e um circulo vermelho em volta do que olhar.
Uso: montar_prints.py <digitado.pdf> <rascunho com dif.json, met/> <pasta dos prints> <casos.json>
casos.json: [{"arquivo","titulo","casos":[{"pg","titulo","frase","imp":"palavras seguidas no impresso","olhar_imp":[indices],
"dig":"palavras seguidas no digitado","olhar_dig":[indices],"rel":[inicio,fim] em pontos a partir da palavra, quando o leitor nao marcou a palavra apagada}]}]. Indice vazio = nada a circular (o trecho falta ali).
So le os dois livros e o rascunho; grava so na pasta dos prints. Se uma frase nao for achada, para com erro."""
import json, os, re, sys, unicodedata
import fitz
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")
LARG = 1500

def norma(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", t)

def achar(lista, frase):
    """indice em 'lista' (palavras normalizadas) onde comeca a frase; -1 se nao existe. '*' vale qualquer palavra."""
    f = [w if w == "*" else norma(w) for w in frase.split()]
    for i in range(len(lista) - len(f) + 1):
        if all(a == "*" or a == b for a, b in zip(f, lista[i:i+len(f)])): return i
    return -1

def letra(t, negrito=False): return ImageFont.truetype("arialbd.ttf" if negrito else "arial.ttf", t)

def recorte(im, caixas, olhar, folga, junta=False, rel=None):
    """linhas inteiras em volta das caixas, com o circulo nas de 'olhar', na largura do print"""
    y0 = max(0, min(c[1] for c in caixas) - folga); y1 = min(im.height, max(c[3] for c in caixas) + folga)
    r = im.convert("RGB").crop((0, int(y0), im.width, int(y1))); d = ImageDraw.Draw(r)
    esq, dir_ = 0, r.width
    fundo = r.convert("L").point(lambda v: 255 if v < 140 else 0).getbbox()
    if rel: k = olhar[0]; caixas = list(caixas); caixas[k] = (caixas[k][0]+rel[0], caixas[k][1], caixas[k][0]+rel[1], caixas[k][3])
    if junta: caixas, olhar = [(min(caixas[k][0] for k in olhar), min(caixas[k][1] for k in olhar), max(caixas[k][2] for k in olhar), max(caixas[k][3] for k in olhar))], [0]
    for k in olhar:
        c = caixas[k]; d.ellipse((c[0]-22, c[1]-y0-14, c[2]+22, c[3]-y0+14), outline=(215, 0, 0), width=6)
    if fundo: esq, dir_ = max(0, fundo[0]-30), min(r.width, fundo[2]+30)
    r = r.crop((esq, 0, dir_, r.height)); f = (LARG-60) / r.width
    return r.resize((LARG-60, max(1, int(r.height*f))), Image.LANCZOS)

def main(pdf, rasc, saida, casos):
    D = json.load(open(os.path.join(rasc, "dif.json"), encoding="utf-8")); A = D["A"]
    doc = fitz.open(pdf); os.makedirs(saida, exist_ok=True)
    pal = [[(w[:4], norma(w[4])) for w in p.get_text("words") if norma(w[4])] for p in doc]
    for g in json.load(open(casos, encoding="utf-8")):
        partes = []
        for c in g["casos"]:
            P = [a for a in A if a["pg"] == c["pg"]]; i = achar([norma(a["t"]) for a in P], c["imp"])
            if i < 0: raise SystemExit(f"p.{c['pg']}: nao achei no impresso: {c['imp']}")
            alvo = P[i:i+len(c["imp"].split())]
            cx = [(a["cx"][0], a["cx"][1], a["cx"][0]+a["cx"][2], a["cx"][1]+a["cx"][3]) for a in alvo]
            a1 = recorte(Image.open(os.path.join(rasc, "met", alvo[0]["m"]+".png")), cx, c["olhar_imp"], c.get("folga", 70), c.get("junta"), c.get("rel"))
            onde = [(n, achar([w[1] for w in q], c["dig"])) for n, q in enumerate(pal)]
            onde = [(n, k) for n, k in onde if k >= 0 and (not c.get("pd") or n+1 == c["pd"])]
            if len(onde) != 1: raise SystemExit(f"p.{c['pg']}: no digitado achei {len(onde)} vezes: {c['dig']}")
            n, k = onde[0]; z = 4
            pix = doc[n].get_pixmap(matrix=fitz.Matrix(z, z)); im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            cd = [tuple(v*z for v in w[0]) for w in pal[n][k:k+len(c["dig"].split())]]
            a2 = recorte(im, cd, c["olhar_dig"], c.get("folga_d", 60))
            partes.append((c, a1, a2, n+1)); print(f"{g['arquivo']}: impresso p.{c['pg']}, digitado p.{n+1}")
        alt = 90 + sum(62+34+44+a1.height+44+a2.height+46 for _, a1, a2, _ in partes)
        T = Image.new("RGB", (LARG, alt), "white"); d = ImageDraw.Draw(T); y = 22
        d.text((30, y), g["titulo"], font=letra(38, True), fill="black"); y += 68
        for c, a1, a2, n in partes:
            d.text((30, y), c["titulo"], font=letra(30, True), fill=(190, 0, 0)); y += 42
            if c["frase"]: d.text((30, y), c["frase"], font=letra(24), fill="black"); y += 40
            for nome, cor, a in ((f"NO LIVRO IMPRESSO, página {c['pg']}", (25, 90, 170), a1),
                                 (f"NO TEXTO DIGITADO, página {n}", (200, 95, 0), a2)):
                d.rectangle((26, y, LARG-26, y+38), fill=cor); d.text((40, y+5), nome, font=letra(24, True), fill="white"); y += 40
                T.paste(a, (30, y)); d.rectangle((26, y-2, LARG-26, y+a.height+1), outline=cor, width=3); y += a.height+6
            y += 34
        T.crop((0, 0, LARG, min(alt, y+4))).save(os.path.join(saida, g["arquivo"]))

if __name__ == "__main__": main(*sys.argv[1:5])
