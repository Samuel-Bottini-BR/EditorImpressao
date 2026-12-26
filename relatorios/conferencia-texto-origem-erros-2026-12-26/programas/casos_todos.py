"""Monta, sozinho, os casos do montar_prints.py para TODAS as palavras que mudam o sentido e TODOS os trechos grandes que faltam
(26 palavras ou mais, ou cortados com "(...)" na lista): acha cada frase da lista achados.txt no impresso e no digitado, mesmo com letra
mal lida, e diz quais palavras marcar. Uso: casos_todos.py <digitado.pdf> <rascunho com dif.json> <achados.txt> <saida.json>
Avisa a frase que casou mal: essa se confere na imagem."""
import difflib, json, os, re, sys
import fitz
from rapidfuzz import fuzz
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montar_prints import norma
pdf, rasc, lista, saida = sys.argv[1:5]
A = json.load(open(rasc + "/dif.json", encoding="utf-8"))["A"]
IMP = {}
for a in A: IMP.setdefault(a["pg"], []).append(norma(a["t"]))
DIG = {n+1: [norma(w[4]) for w in p.get_text("words") if norma(w[4])] for n, p in enumerate(fitz.open(pdf))}

def limpa(t): return re.sub(r"\s*\([^()]*(página|parágrafo|repetid|frase|cortad|capítulo|corpo)[^()]*\)\s*$", "", t).replace("(...)", "[...]")
def pals(t): return [norma(w) for w in t.split() if norma(w)]
def perto(pags, f):
    """(nota, pagina, inicio, fim) do lugar mais parecido com a lista de palavras f"""
    alvo, melhor = " ".join(f), (0, 0, 0, 0)
    for p, L in pags.items():
        for i in range(max(1, len(L) - len(f) + 1)):
            n = fuzz.ratio(alvo, " ".join(L[i:i+len(f)]))
            if n > melhor[0]: melhor = (n, p, i, min(len(L), i+len(f)))
    return melhor
def marca(f, quais, L):
    """leva as palavras 'quais' da frase f para o lugar delas em L, que o leitor pode ter partido"""
    r = set()
    for j in quais: r.add(max(range(len(L)), key=lambda k: fuzz.ratio(f[j], L[k]) - 12*abs(k-j)))
    return sorted(r)

# lugares que o leitor nao leu, ou leu fora do lugar, vistos na imagem: o pedaco da pagina (fracoes) e, nos trechos, onde comecam e acabam
PEDACO = {(47, "em vez do"): {"r": [.14, .475, .85, .545], "c": [[.57, .497, .84, .52], [.155, .515, .34, .535]]},
          (98, "o ar é um"): {"r": [.2, .54, .86, .612], "c": [[.513, .556, .567, .579]]},
          (191, "não haver"): {"r": [.12, .888, .95, .953], "c": [[.303, .915, .392, .942]]}}
TRECHO = {(34, "Êle não p"): (27, 80), (36, "Alguns cr"): (24, 63), (74, "Do contrá"): (107, 133), (112, "Houve, si"): (19, 87), (118, "Poderíamo"): (222, 246), (190, "E não se "): (13, 86)}
PULA = {(107, "Estas são"), (115, "(...) ele")}   # continuacao de trecho que comeca na pagina anterior e ja aparece la

sent, falta = [], []
linhas = [l.rstrip("\n").split("\t") + ["", ""] for l in open(lista, encoding="utf-8")]
for pg, tipo, imp, dig, *_ in [l for l in linhas if l[0].isdigit()]:
    pg = int(pg)
    if tipo == "SENTIDO" and not dig.startswith("(cortado"):
        a, b = pals(limpa(imp)), pals(limpa(dig)); ma, mb = [], []
        for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
            if op != "equal": ma += range(i, j); mb += range(k, l)
        if not ma + mb: ma = mb = [n for n, (x, y) in enumerate(zip(limpa(imp).split(), limpa(dig).split())) if x != y]   # so a pontuacao muda
        na = perto({pg: IMP[pg]}, a); nb = perto(DIG, b)
        if min(na[0], nb[0]) < 88: print("conferir", pg, round(na[0]), round(nb[0]), imp, "|", dig)
        i = {"p": pg, "k": na[2:4], "olhar": marca(a, ma, IMP[pg][na[2]:na[3]])}; d = {"p": nb[1], "k": nb[2:4], "olhar": marca(b, mb, DIG[nb[1]][nb[2]:nb[3]])}
        if (pg, imp[:9]) in PEDACO: i = {"p": pg, **PEDACO[pg, imp[:9]]}
        sent.append({"titulo": f"Página {pg} do livro, página {nb[1]} do digitado", "i": i, "d": d})
    if tipo == "FALTA" and (len(imp.split()) >= 26 or "[...]" in limpa(imp) and len(imp.split()) > 11):
        if (pg, imp[:9]) in PULA: continue
        imp = imp.replace("(nota do impresso) ", "")
        t = [x for x in limpa(imp).split("[...]")]; a = pals(t[0])[:7]; z = pals(t[-1])[-7:]
        if not a: continue
        na = perto({pg: IMP[pg]}, a); nz = perto({pg: IMP[pg]}, z)
        fim = nz[3]
        if nz[0] < 70 or fim <= na[2]: fim = len(IMP[pg]); print("ate o fim da pagina", pg, imp[:60])
        if (pg, imp[:9]) in TRECHO: na = (99, pg, *TRECHO[pg, imp[:9]]); fim = na[3]
        if na[0] < 80: print("comeco mal lido", pg, round(na[0]), imp[:60])
        mais = 80 if (pg, imp[:9]) in {(34, "Êle não p"), (190, "E não se ")} else 0   # a ultima linha, que o leitor nao leu
        antes = IMP[pg][max(0, na[2]-8):na[2]]; c = {"titulo": f"Página {pg} do livro: não está no digitado", "i": {"p": pg, "k": [na[2], fim], "barra": 1, "mais": mais}}
        if len(antes) >= 5:
            nb = perto(DIG, antes)
            if nb[0] >= 80: c["titulo"] = f"Página {pg} do livro: no digitado, o texto pula este pedaço"; c["d"] = {"p": nb[1], "k": nb[2:4], "olhar": [nb[3]-nb[2]-1]}
            else: print("antes nao achado", pg, round(nb[0]), " ".join(antes))
        falta.append(c)
print(len(sent), "de sentido,", len(falta), "que faltam")
G = []
for nome, tit, L, n in (("todas-as-palavras-que-mudam-o-sentido", "Todas as palavras que mudam o sentido", sent, 5), ("todos-os-trechos-grandes-que-faltam", "Todos os trechos grandes que faltam", falta, 3)):
    q = (len(L)+n-1)//n
    for k in range(q): G.append({"larg": 1100, "arquivo": f"{nome}-{k+1:02d}.png", "titulo": f"{tit}, folha {k+1} de {q}", "casos": L[k*n:k*n+n]})
json.dump(G, open(saida, "w", encoding="utf-8"), ensure_ascii=False)
