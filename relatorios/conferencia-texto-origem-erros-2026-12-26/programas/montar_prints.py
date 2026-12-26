"""Monta os prints da conferencia: o livro impresso (faixa azul) em cima do mesmo lugar do texto digitado (faixa laranja), com o que
olhar marcado em vermelho. Partiu do montar_prints.py da conferencia das Filosofias; aqui tambem mostra trecho que falta e pedaco de pagina.
Uso: montar_prints.py <digitado.pdf> <rascunho com dif.json, met/> <pasta dos prints> <casos.json>
casos.json: [{"arquivo","titulo","casos":[caso]}]; cada caso tem "titulo", "frase" e as partes "i" (impresso) e "d" (digitado, uma ou lista):
  palavras: {"p":pagina,"t":"palavras seguidas","olhar":[indices],"folga":pontos}    circulo nas palavras de 'olhar'; '*' vale qualquer palavra
  falta:    {"p":pagina,"de":"primeiras palavras","ate":"ultimas palavras","folga"}  risco vermelho ao lado das linhas entre as duas
  indices:  {"p":pagina,"k":[inicio,fim],"olhar" ou "barra":1}                   o mesmo, pelo numero da palavra (casos_todos.py)
  pedaco:   {"p":pagina,"r":[x0,y0,x1,y1],"c":[[x0,y0,x1,y1]]}                       fracoes da pagina; 'c' = circulos, tambem em fracoes
So le os livros e o rascunho; grava so na pasta dos prints. Se uma frase nao for achada, ou for achada duas vezes, para com erro."""
import json, math, os, re, sys, unicodedata
import fitz
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")
LARG, VERM, Z = 1500, (215, 0, 0), 4

PALETA = Image.new("P", (1, 1))   # poucas cores fixas: o arquivo fica leve e o vermelho continua vermelho
PALETA.putpalette([v for i in range(12) for v in (i*255//11,)*3] + [215, 0, 0, 235, 128, 128, 25, 90, 170, 200, 95, 0])

def norma(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", t)

def achar(lista, frase, quem):
    """indice onde comeca a frase na lista de palavras normalizadas; erro se nao existe ou se existe mais de uma vez"""
    f = [w if w == "*" else norma(w) for w in frase.split()]
    r = [i for i in range(len(lista) - len(f) + 1) if all(a == "*" or a == b for a, b in zip(f, lista[i:i+len(f)]))]
    if len(r) != 1: raise SystemExit(f"{quem}: achei {len(r)} vezes: {frase}")
    return r[0]

def letra(t, negrito=False): return ImageFont.truetype("arialbd.ttf" if negrito else "arial.ttf", t)

def escrever(d, y, t, f, cor):
    """uma linha de texto; erro se ela passar da borda do print"""
    if 30 + d.textlength(t, font=f) > LARG - 20: raise SystemExit(f"nao cabe na largura: {t}")
    d.text((30, y), t, font=f, fill=cor)

def desentorta(cx, g, tam):
    """a caixa da palavra no lugar certo da imagem: o leitor do Windows da o lugar com a folha ja endireitada; aqui se desfaz esse giro"""
    x, y, w, h = cx; dx, dy = x + w/2 - tam[0]/2, y + h/2 - tam[1]/2
    X, Y = tam[0]/2 + dx*math.cos(g) - dy*math.sin(g), tam[1]/2 + dx*math.sin(g) + dy*math.cos(g)
    return (X - w/2, Y - h/2, X + w/2, Y + h/2)

def recorte(im, pal, c, quem):
    """o pedaco da pagina que mostra o caso, ja marcado e na largura do print. pal = [(caixa, palavra normalizada)]"""
    im = im.convert("RGB"); L, H = im.size; d = ImageDraw.Draw(im)
    if "r" in c:
        for e in c.get("c", []): d.ellipse((e[0]*L, e[1]*H, e[2]*L, e[3]*H), outline=VERM, width=7)
        r = im.crop((int(c["r"][0]*L), int(c["r"][1]*H), int(c["r"][2]*L), int(c["r"][3]*H)))
    else:
        nomes = [w[1] for w in pal]
        if "k" in c: a, b = c["k"]
        elif "de" in c:
            a = achar(nomes, c["de"], quem); b = achar(nomes, c["ate"], quem) + len(c["ate"].split())
        else:
            a = achar(nomes, c["t"], quem); b = a + len(c["t"].split())
        cx = [w[0] for w in pal[a:b]]; g = c.get("folga", 65 if quem[0] == "i" else 92)
        y0, y1 = max(0, int(min(x[1] for x in cx) - g)), min(H, int(max(x[3] for x in cx) + g + c.get("mais", 0)))
        for k in c.get("olhar", []): d.ellipse((cx[k][0]-20, cx[k][1]-13, cx[k][2]+20, cx[k][3]+13), outline=VERM, width=6)
        dentro = [w[0] for w in pal if w[0][3] > y0 and w[0][1] < y1]
        x0, x1 = max(0, int(min(x[0] for x in dentro)) - 60), min(L, int(max(x[2] for x in dentro)) + 40)
        if "de" in c or c.get("barra"): d.rectangle((x0+12, min(x[1] for x in cx), x0+24, max(x[3] for x in cx) + c.get("mais", 0)), fill=VERM)
        r = im.crop((x0, y0, x1, y1))
    f = min((LARG-60) / r.width, c.get("alt", 1500) / r.height); r = r.resize((int(r.width*f), int(r.height*f)), Image.LANCZOS)
    T = Image.new("RGB", (LARG-60, r.height), "white"); T.paste(r, ((LARG-60-r.width)//2, 0)); return T

def main(pdf, rasc, saida, casos):
    A = json.load(open(os.path.join(rasc, "dif.json"), encoding="utf-8"))["A"]; doc = fitz.open(pdf); os.makedirs(saida, exist_ok=True)
    def impresso(c):
        p = c["p"]; m = f"f{(p-14)//2:03d}" + ("d" if p % 2 else "e")
        im = Image.open(os.path.join(rasc, "met", m+".png")); g = math.radians(float(open(os.path.join(rasc, "met", m+".ang")).read()))
        pal = [(desentorta(a["cx"], g, im.size), norma(a["t"])) for a in A if a["pg"] == p]
        return recorte(im, pal, c, f"impresso p.{p}")
    def digitado(c):
        g = doc[c["p"]-1]; x = g.get_pixmap(matrix=fitz.Matrix(Z, Z)); im = Image.frombytes("RGB", (x.width, x.height), x.samples)
        return recorte(im, [(tuple(v*Z for v in w[:4]), norma(w[4])) for w in g.get_text("words") if norma(w[4])], c, f"digitado p.{c['p']}")
    for g in json.load(open(casos, encoding="utf-8")):
        blocos = []
        for c in g["casos"]:
            B = []
            for chave, faz, nome, cor in (("i", impresso, "NO LIVRO IMPRESSO", (25, 90, 170)), ("d", digitado, "NO TEXTO DIGITADO", (200, 95, 0))):
                L = c.get(chave) or []
                for parte in (L if isinstance(L, list) else [L]): B.append((f"{nome}, página {parte['p']}" + parte.get("nota", ""), cor, faz(parte)))
            blocos.append((c, B))
        alt = 110 + sum(130 + sum(a.height+60 for *_, a in B) for _, B in blocos)
        T = Image.new("RGB", (LARG, alt), "white"); d = ImageDraw.Draw(T); escrever(d, 22, g["titulo"], letra(38, True), "black"); y = 90
        for c, B in blocos:
            escrever(d, y, c["titulo"], letra(30, True), (190, 0, 0)); y += 42
            if c.get("frase"): escrever(d, y, c["frase"], letra(24), "black"); y += 40
            for nome, cor, a in B:
                d.rectangle((26, y, LARG-26, y+38), fill=cor); d.text((40, y+5), nome, font=letra(24, True), fill="white"); y += 40
                T.paste(a, (30, y)); d.rectangle((26, y-2, LARG-26, y+a.height+1), outline=cor, width=3); y += a.height+8
            y += 32
        T = T.crop((0, 0, LARG, min(alt, y))); w = g.get("larg", LARG)   # "larg": print menor, para nao pesar
        T.resize((w, T.height*w//LARG), Image.LANCZOS).quantize(palette=PALETA, dither=Image.Dither.NONE).save(os.path.join(saida, g["arquivo"])); print(g["arquivo"], T.width, y)

if __name__ == "__main__": main(*sys.argv[1:5])
