"""Nas palavras que o alinhamento deu como iguais, separa: acento que mudou de verdade, ortografia antiga (circunflexo/grave tirado, trema,
consoante muda), maiuscula, e pontuacao. So vale o que nenhuma das leituras confirma.
Uso: pequenas.py <dif.json> <dif_v1.json> ... (Da conferencia das Filosofias; mudou: varias leituras e a consoante muda.)"""
import json, sys, re, collections, unicodedata
from juntar import ler, mapa

def letras(t): return "".join(c for c in t if c.isalnum() or unicodedata.combining(c))
def pontos(t): return re.sub(r"[\s—–\-‐­•*»«\"“”'’`´]", "", "".join(c for c in t.replace("…", "...") if not c.isalnum()))
def muda(t): return re.sub(r"c(?=[cçt])|p(?=[cçt])", "", t)

def antiga(a, b):
    """a (impresso) vira b (digitado) so por tirar circunflexo/grave da ortografia antiga, o trema ou a consoante muda"""
    a, b = muda(a), muda(b)
    dif = [(x, y) for x, y in zip(a, b) if x != y]
    return len(a) == len(b) and all((x in "êôâ" and y in "eoa") or (x in "àòèìù" and y in "aoeiu") or (x, y) in (("ü", "u"), ("u", "ü")) for x, y in dif)

def pequenas(caminhos):
    """[(palavra do impresso, palavra do digitado, tipo)] so com o que nenhuma leitura confirma; conta a ortografia antiga"""
    Ds = [ler(p) for p in caminhos]; Ms = [mapa(D) for D in Ds]; B = Ds[0]["B"]; sai, conta = [], collections.Counter()
    for j, b in enumerate(B):
        ls = [D["A"][m[j]] for D, m in zip(Ds, Ms) if j in m]
        if not ls: continue
        lb = letras(b["t"]); a = Ds[0]["A"][Ms[0][j]] if j in Ms[0] else ls[0]
        iguais = lambda f: len(ls) >= 3 and collections.Counter(f(x) for x in ls).most_common(1)[0][1] >= 3    # as leituras concordam entre si
        if all(letras(x["t"]) != lb for x in ls) and iguais(lambda x: letras(x["t"])):
            if any(antiga(letras(x["t"]).lower(), lb.lower()) for x in ls): conta["antiga"] += 1
            else: sai.append((j, a, b, "letra"))
        if all(pontos(x["bruto"]) != pontos(b["bruto"]) for x in ls) and iguais(lambda x: pontos(x["bruto"])): sai.append((j, a, b, "ponto"))
    return Ds[0], sai, conta

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); D, s, c = pequenas(sys.argv[1:]); print(len(s), collections.Counter(x[3] for x in s), c)
