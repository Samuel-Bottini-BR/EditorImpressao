"""Le a forma do digitado (so leitura): letras e tamanhos, titulos e onde caem na pagina, recuo do comeco dos paragrafos, itens sem espaco,
paragrafos em negrito, e faz folhas de contato para olhar. Uso: diagramacao.py <digitado.pdf> <rascunho>"""
import collections, re, sys
import fitz
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
pdf, S = sys.argv[1:]; doc = fitz.open(pdf); letras = collections.Counter(); rec = {}; tit = []; pag = []; itens = []; fim = []
for n, g in enumerate(doc, 1):
    L = []
    for b in g.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"])
            if not t.strip(): continue
            for s in l["spans"]:
                if s["text"].strip(): letras[(s["font"], round(s["size"], 1))] += len(s["text"])
            L.append((round(l["bbox"][1]), round(l["bbox"][0]), round(l["bbox"][2]), round(l["spans"][0]["size"], 1), t.strip()))
    L.sort(); corpo = [x for x in L if x[3] >= 10.5 and not re.fullmatch(r"\d+", x[4])]
    for y, x0, x1, z, t in corpo:
        if t.upper() == t and len(re.sub(r"\W|\d", "", t)) > 4 and "(" not in t[:1]: tit.append((n, y, x0, t))
        if re.match(r"^(\d{1,2}|[a-z])\)\S", t): itens.append((n, t[:40]))
    c = collections.Counter(x[1] for x in corpo); esq = min(c) if c else 0
    rec[n] = sorted(c.items()); fim.append((n, corpo[-1][0] if corpo else 0))
print("LETRAS", letras.most_common(20)); print("TITULOS"); [print("  ", t) for t in tit]
print("ITENS sem espaco", len(itens), itens)
print("RECUOS"); [print(n, r) for n, r in rec.items()]
print("FIM DO TEXTO < 600:", [f for f in fim if f[1] < 600])
P = []
for g in doc:
    x = g.get_pixmap(dpi=68); P.append(Image.frombytes("RGB", (x.width, x.height), x.samples))
w, h = P[0].size
for k in range(0, len(P), 6):
    W = Image.new("RGB", (w * 3 + 12, h * 2 + 6), "gray")
    for i, x in enumerate(P[k:k+6]): W.paste(x, ((i % 3) * (w + 6), (i // 3) * (h + 6)))
    W.save(f"{S}/r/dg{k//6:02d}.png")
print(len(P), w, h)
