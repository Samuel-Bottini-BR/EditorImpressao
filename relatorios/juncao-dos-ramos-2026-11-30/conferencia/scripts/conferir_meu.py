"""Conferente: refaz as contas do inventario direto do git (somente leitura). Nao usa scripts/conferir.py."""
import subprocess, re, random, sys, collections
R = r"D:\programas\EditorImpressao\.claude\worktrees\obra-juncao"
INV = R + r"\relatorios\juncao-dos-ramos-2026-11-30\inventario.md"
BASE, F1, OB0, TRI, TRIB = "66a91d44", "0c2ad709", "48f1e09c", "3fbea37c", "336d2a37"
def git(*a):
    return subprocess.run(["git", "-C", R, "-c", "core.quotepath=off", *a], capture_output=True, check=True).stdout.decode("utf-8")
def ns(a, b, rename=True):
    out = git("diff", "-z", "--name-status", "-M" if rename else "--no-renames", a, b).split("\0")
    res = []; i = 0
    while i < len(out) and out[i]:
        s = out[i]
        if s[0] in "RC": res.append((s, out[i+1], out[i+2])); i += 3
        else: res.append((s, None, out[i+1])); i += 2
    return res
def eh_programa(p):
    return p.split("/")[0] in ("core","ui","tests","regras_dos_agentes","ganchos") or ("/" not in p and p.endswith(".py"))
f1_r = ns(BASE, F1, True); f1 = ns(BASE, F1, False)
print("fase-1 sem -M:", len(f1), collections.Counter(s[0] for s,_,_ in f1))
print("fase-1 com -M:", len(f1_r), collections.Counter(s[0] for s,_,_ in f1_r))
f1p = {p for _,_,p in f1}
ob0 = {p for _,_,p in ns(BASE, OB0, False)}
obH = {p for _,_,p in ns(BASE, "4666b538", False)}
print("obra ate 48f1e09c:", len(ob0), " ate HEAD:", len(obH))
ob_status = {p:s for s,_,p in ns(BASE, OB0, False)}
both = sorted(f1p & ob0)
print("nos dois:", len(both)); [print("  ", ob_status[p], p) for p in both]
py = sorted(p for p in f1p if p.endswith(".py") and not eh_programa(p))
pyprog = sorted(p for p in f1p if p.endswith(".py") and eh_programa(p))
print(".py fora do programa:", len(py), " .py programa:", pyprog)
tri = ns(TRIB, TRI, False); print("triagem:", len(tri), {p.rsplit('/',1)[0] for _,_,p in tri})
# tabelas do inventario
txt = open(INV, encoding="utf-8").read()
def secao(ini, fim):
    a = txt.index(ini); b = txt.index(fim, a+5) if fim else len(txt); return txt[a:b]
def linhas(sec):
    r = []
    for l in sec.splitlines():
        if l.startswith("| `"):
            c = [x.strip() for x in l.strip().strip("|").split(" | ")]
            c[0] = c[0].strip("`"); r.append(c)
    return r
t1 = linhas(secao("## Tabela 1", "## Tabela 2")); t2 = linhas(secao("## Tabela 2", "## Tabela 3"))
t3 = linhas(secao("## Tabela 3", "## Tabela 4")); t4 = linhas(secao("## Tabela 4", "## Tabela 5")); t5 = linhas(secao("## Tabela 5", "## Resultado"))
print("linhas T1/T2/T3/T4/T5:", len(t1), len(t2), len(t3), len(t4), len(t5))
inv1 = {c[0]: c for c in t1}
print("T1 caminhos unicos:", len(inv1), " == git:", set(inv1) == f1p, "faltam:", sorted(f1p-set(inv1))[:5], "sobram:", sorted(set(inv1)-f1p)[:5])
print("classif:", collections.Counter(c[3] for c in t1))
t2c = [c[0] for c in t2]
print("T2 =", len(t2c), "py=", set(t2c) == set(py), "rodar_suite em T2 (linhas):", [c for c in t2 if 'rodar_suite' in c[0]])
print("T2 tem 'Caminho|O que faz|Class' linha extra? ", [c for c in t2 if len(c)==3])
# nos dois mas "trazer igual"?
print("nos dois e classificados trazer igual:", [p for p in both if inv1.get(p,['','','','?'])[3]=="trazer igual"])
for p in both: print("  ", p, "->", inv1.get(p)[1:] if p in inv1 else "AUSENTE")
# status A/M/D/R coluna fase-1 vs git
st = {p:s for s,_,p in f1}
bad = [(p, inv1[p][1], st[p]) for p in inv1 if p in st and inv1[p][1][0] != st[p][0]]
print("coluna fase-1 diferente do git:", len(bad), bad[:10])
badob = [(p, inv1[p][2], ob_status.get(p,'nada')) for p in inv1 if p in st and (inv1[p][2][0] if inv1[p][2]!='nada' else 'n') != (ob_status.get(p,'nada')[0] if p in ob_status else 'n')]
print("coluna obra diferente do git (ate 48f1e09c):", len(badob), badob[:10])
# apagados e acentos/espacos
print("D no fase-1:", [p for p in f1p if st[p]=='D'])
print("nomes nao-ascii/espaco:", [p for p in f1p if re.search(r"[^\x21-\x7e]", p)])
if "--sorteio" in sys.argv:
    seed = int(sys.argv[sys.argv.index("--sorteio")+1]); random.seed(seed)
    por = collections.defaultdict(list)
    for p in sorted(f1p): por[p.split("/")[0] if "/" in p else "(raiz)"].append(p)
    print("grupos:", {k: len(v) for k,v in por.items()})
    todos = sorted(f1p); amostra = random.sample(todos, 20)
    print("semente", seed, "amostra:")
    for p in amostra: print(" ", p)
