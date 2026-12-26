"""Lista os lugares em que as palavras nao batem, com uma palavra de contexto de cada lado, para conferir na imagem.
Uso: listar.py <saida.json> [de] [ate]  (paginas do livro)   (Da conferencia das Filosofias.)"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")

def grupos(D):
    G = []
    for t, a, b, c, d in D["ops"]:
        if t == "equal": continue
        if G and a - G[-1][1] <= 1: G[-1][1] = b; G[-1][3] = d
        else: G.append([a, b, c, d])
    return G

if __name__ == "__main__":
    D = json.load(open(sys.argv[1], encoding="utf-8")); A, B = D["A"], D["B"]
    de, ate = (int(x) for x in (sys.argv[2:4] or (0, 999)))
    pg = None
    for n, (a, b, c, d) in enumerate(grupos(D)):
        q = A[min(a, len(A)-1)]
        if not de <= q["pg"] <= ate: continue
        if q["pg"] != pg: pg = q["pg"]; print(f"== p.{pg} ({q['m']}) dig {B[min(c, len(B)-1)]['d']}")
        i = " ".join(x["bruto"] for x in A[a:b]); g = " ".join(x["bruto"] for x in B[c:d])
        ant = A[a-1]["bruto"] if a else ""; dep = A[b]["bruto"] if b < len(A) else ""
        print(f"{n}: {ant} [{i} | {g}] {dep}"[:400])
