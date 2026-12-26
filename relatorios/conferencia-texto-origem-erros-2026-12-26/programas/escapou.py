"""Repescagem: mostra os lugares que o juntar.py deixou de fora como "o leitor so escreveu mal", mas em que alguma leitura traz
palavras de verdade diferentes das do digitado (ex.: "compreendido nitidamente a" no lugar de "compreendido a"). Achado em 26/12/2026:
o juntar.py so olhava lugares com o mesmo numero de palavras. O que sai daqui se decide na imagem.
Uso: escapou.py <dif.json> <dif_v1.json> ..."""
import sys, collections
from listar import grupos
from juntar import ler, mapa, juntar

def escapou(caminhos):
    Ds = [ler(p) for p in caminhos]; M = [mapa(D) for D in Ds]; D = Ds[0]; B = D["B"]
    ja = {(g[2], g[3]) for g in juntar(caminhos)[1]}
    conta = collections.Counter(x["n"] for d in Ds for x in d["A"]); vb = {x["n"] for x in B}
    boa = lambda n: n in vb or conta[n] >= 3
    sai = []; vistos = set()
    for E in Ds:                                   # os lugares de todas as leituras, nao so da primeira
        for a, b, c, d in grupos(E):
            if (c, d) in vistos or any(x < d + 1 and y > c - 1 for x, y in ja): continue
            vistos.add((c, d)); alvo = tuple(x["n"] for x in B[c:d]); v = []
            for F, m in zip(Ds, M):
                if c-1 in m and d in m: v.append((tuple(x["n"] for x in F["A"][m[c-1]+1:m[d]]), " ".join(x["bruto"] for x in F["A"][m[c-1]+1:m[d]])))
            if any(k == alvo for k, _ in v): continue          # alguma leitura confirma o digitado
            bons = [t for k, t in v if k != alvo and all(boa(n) for n in k) and "".join(k) != "".join(alvo)]
            rep = [k for k, n in collections.Counter(k for k, _ in v).items() if n >= 2 and "".join(k) != "".join(alvo)]
            if bons or rep: sai.append((c, d, a, E, sorted({t for _, t in v})))
    return D, sorted(sai, key=lambda s: s[0])

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); D, s = escapou(sys.argv[1:]); B = D["B"]; print(len(s))
    for c, d, a, E, v in s:
        pg = E["A"][min(a, len(E["A"])-1)]
        print(f"p.{pg['pg']} {pg['m']} d.{B[min(c, len(B)-1)]['d']}: {' '.join(x['bruto'] for x in B[max(0,c-3):c])} [{' '.join(x['bruto'] for x in B[c:d])}] {' '.join(x['bruto'] for x in B[d:d+2])}  <<  {' / '.join(v)}"[:420])
