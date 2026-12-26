"""Compara onde comeca cada paragrafo nos dois (o recuo da primeira linha), nas palavras que o alinhamento casou. So aponta: decide-se na
imagem. E confere em que pagina esta a chamada de cada nota do digitado e em que pagina(s) esta o texto dela.
Uso: paragrafos.py <dif.json> <digitado.pdf>"""
import json, re, statistics, sys
import fitz
from juntar import mapa
sys.stdout.reconfigure(encoding="utf-8")
D = json.load(open(sys.argv[1], encoding="utf-8")); A, B = D["A"], D["B"]; inv = mapa(D)      # digitado -> impresso
def linhas(X, chave, x, y, salto):
    L = []
    for i, w in enumerate(X):
        k = chave(w)
        if L and L[-1][0] == k and x(w) > x(X[i-1]) - 5 and abs(y(w) - L[-1][3]) < salto: L[-1][2] = i; L[-1][3] = y(w)
        else: L.append([k, i, i, y(w), x(w)])
    return L
def comeco(X, chave, x, y, salto, rec):
    L = linhas(X, chave, x, y, salto); c = set(); prim = set()
    for n, l in enumerate(L):
        prim.add(l[1]); viz = [m[4] for m in L[max(0, n-3):n+4] if m[0] == l[0] and m is not l]
        if viz and l[4] - statistics.median_low(viz) > rec: c.add(l[1])
    return c, prim
ia, pa = comeco(A, lambda w: w["m"], lambda w: w["cx"][0], lambda w: w["cx"][1] + w["cx"][3] / 2, 45, 45)
ib, pb = comeco(B, lambda w: w["d"], lambda w: w["x"], lambda w: w["y"], 4, 15)
fim = lambda X, i: re.search(r'[.:;!?]\W*$', X[i-1]["bruto"]) and re.match(r'\W*([A-ZÀ-Ý0-9]|\w\))', X[i]["bruto"])   # so vale depois de fim de frase
so_d = [(j, inv[j]) for j in sorted(ib) if j in inv and j-1 in inv and inv[j-1] == inv[j]-1 and inv[j] not in ia and fim(B, j)]
fw = {v: k for k, v in inv.items()}
so_i = [(fw[i], i) for i in sorted(ia) if i in fw and i-1 in fw and fw[i-1] == fw[i]-1 and fw[i] not in ib and fim(A, i)]
print("paragrafos", len(ia), len(ib), "so no digitado", len(so_d), "so no impresso", len(so_i))
for nome, L in (("PARAGRAFO NOVO SO NO DIGITADO", so_d), ("PARAGRAFO QUE O DIGITADO JUNTOU", so_i)):
    print(nome)
    for j, i in L: print(f"  p.{A[i]['pg']} d.{B[j]['d']}: {' '.join(w['bruto'] for w in B[j-4:j])} // {' '.join(w['bruto'] for w in B[j:j+5])}")
doc = fitz.open(sys.argv[2]); cham, txt = {}, {}
for n, g in enumerate(doc, 1):
    dr = None
    for b in g.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                t = s["text"].strip()
                if re.fullmatch(r"\d{1,2}", t) and s["size"] < 9: (txt if s["size"] < 7 else cham).setdefault(int(t), n)
                if round(s["size"], 1) == 10 and s["bbox"][1] > 600 and len(t) > 1: dr = True
    if dr: txt.setdefault("p", []).append(n)
print("NOTAS com texto em pagina diferente da chamada:", [(k, cham[k], txt.get(k)) for k in sorted(cham) if txt.get(k) != cham[k]], "\nchamadas", len(cham), "paginas com texto de nota", txt.get("p"))
