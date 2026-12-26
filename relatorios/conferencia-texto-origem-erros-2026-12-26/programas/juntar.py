"""Junta as quatro leituras do impresso e deixa so os lugares que NENHUMA leitura confirmou igual ao digitado.
Regra (so aqui): um lugar do digitado esta confirmado quando alguma leitura tem as mesmas palavras, na mesma ordem, sem nada no meio,
da palavra anterior ate a palavra seguinte. O que sobra se decide na imagem.
Trecho do impresso que falta no corpo do digitado e procurado nas notas de rodape dele (o digitado passou trechos para notas).
Uso: juntar.py <dif.json> <dif_v1.json> ... -> imprime os lugares; juntar(...) devolve a lista."""
import json, sys, re
from rapidfuzz import fuzz
from listar import grupos
from comparar import norma

def ler(p): return json.load(open(p, encoding="utf-8"))

def mapa(D):
    m = {}
    for t, a, b, c, d in D["ops"]:
        if t == "equal":
            for k in range(b-a): m[c+k] = a+k
    return m

def notas_inteiras(D):
    n = {}; atual = None
    for pg, y, t in D["notas"]:
        t = t.strip()
        if re.fullmatch(r"\d+", t) and y < 725: continue            # a chamada no texto
        k = re.match(r"(\d+)\s", t + " ")
        if k and int(k[1]) == (atual or 0) + 1: atual = int(k[1]); n[atual] = [pg, t]
        elif atual: n[atual][1] += " " + t
    return n

def so_leitura_ruim(ia, ib, vocab):
    """o leitor so escreveu mal a mesma coisa: o que ele leu nao e palavra nenhuma do livro e se parece com o digitado"""
    if not ia or not ib: return False
    da = {x["n"] for x in ib}
    if any(x["n"] in vocab and x["n"] not in da and len(x["n"]) > 2 for x in ia): return False
    return fuzz.ratio("".join(x["n"] for x in ia), "".join(x["n"] for x in ib)) >= 70

def confirmado(Ds, M, c, d):
    """duas leituras ou mais viram a MESMA outra palavra no lugar do digitado (ex.: Salientam-se no lugar de Destacam-se)"""
    v = []
    for D, m in zip(Ds, M):
        if c-1 in m and d in m and m[d] - m[c-1] == d - c + 1: v.append(tuple(x["n"] for x in D["A"][m[c-1]+1:m[d]]))
    alvo = tuple(x["n"] for x in Ds[0]["B"][c:d])
    return any(v.count(k) >= 2 and k != alvo for k in v)

def juntar(caminhos):
    Ds = [ler(p) for p in caminhos]; D = Ds[0]; A, B = D["A"], D["B"]; M = [mapa(x) for x in Ds]
    notas = {k: (pg, " ".join(filter(None, (norma(w) for w in t.split()[1:])))) for k, (pg, t) in notas_inteiras(D).items()}
    sai = []; vocab = {x["n"] for x in B}
    for a, b, c, d in grupos(D):
        lim = range(max(0, c-1), min(len(B), d+1))
        if any(all(j in m for j in lim) and all(m[j+1] == m[j]+1 for j in lim[:-1]) for m in M): continue
        if so_leitura_ruim(A[a:b], B[c:d], vocab) and not (d - c == b - a and confirmado(Ds, M, c, d)): continue
        falta = " ".join(x["n"] for x in A[a:b]); nota = None
        if b - a >= 6:
            for k, (pg, t) in notas.items():
                r = fuzz.partial_ratio(t, falta) if len(t) < len(falta) else fuzz.partial_ratio(falta, t)
                if r > 72: nota = (k, pg, round(r))
        sai.append((a, b, c, d, nota))
    return D, sai

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); D, G = juntar(sys.argv[1:]); print(len(grupos(D)), "->", len(G))
