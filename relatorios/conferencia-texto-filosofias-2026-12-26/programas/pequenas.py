"""Nas palavras que o alinhamento deu como iguais, separa: acento que mudou de verdade, circunflexo/grave da ortografia antiga,
maiuscula, e pontuacao. Uso: pequenas.py <saida.json> [acento|ponto|caixa|resumo]"""
import json, sys, re, collections, unicodedata
sys.stdout.reconfigure(encoding="utf-8")

def letras(t): return "".join(c for c in t if c.isalnum() or unicodedata.combining(c))
def pontos(t): return re.sub(r"[\s—–\-‐­•*»«\"“”'’`´]", "", "".join(c for c in t.replace("…", "...") if not c.isalnum()))

def antiga(a, b):
    """a (impresso) vira b (digitado) so por tirar circunflexo/grave da ortografia antiga ou trocar o trema"""
    t = unicodedata.normalize("NFD", a)
    dif = [(x, y) for x, y in zip(a, b) if x != y]
    return len(a) == len(b) and all((x in "êôâ" and y in "eoa") or (x in "àòèìù" and y in "aoeiu") for x, y in dif)

def pares(D):
    A, B = D["A"], D["B"]
    for t, a, b, c, d in D["ops"]:
        if t == "equal":
            for k in range(b-a): yield a+k, A[a+k], B[c+k]

if __name__ == "__main__":
    D = json.load(open(sys.argv[1], encoding="utf-8")); A = D["A"]; modo = sys.argv[2]
    c = collections.Counter(); ex = collections.Counter()
    for i, a, b in pares(D):
        la, lb = letras(a["t"]), letras(b["t"])
        amb = " ".join(x["bruto"] for x in A[max(0, i-3):i]); dep = " ".join(x["bruto"] for x in A[i+1:i+3])
        if la.lower() != lb.lower():
            tipo = "antiga" if antiga(la.lower(), lb.lower()) else "acento"
            c[tipo] += 1; ex[(tipo, la.lower(), lb.lower())] += 1
            if modo == "acento" and tipo == "acento": print(f"p{a['pg']} d{b['d']} {amb} [{a['t']} | {b['t']}] {dep}")
        elif la != lb:
            c["caixa"] += 1
            if modo == "caixa": print(f"p{a['pg']} d{b['d']} {amb} [{a['t']} | {b['t']}] {dep}")
        if pontos(a["bruto"]) != pontos(b["bruto"]):
            c["ponto"] += 1
            if modo == "ponto": print(f"p{a['pg']} d{b['d']} {amb} [{a['bruto']} | {b['bruto']}] {dep}")
    if modo == "resumo":
        print(c); print([(k, n) for k, n in ex.most_common() if k[0] == "antiga"][:60])
