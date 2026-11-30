"""Conferente: sorteio de 20 linhas da tabela 1 e conferencias 3,5,6,7,8 pela soma do git (so leitura)."""
import subprocess, random, sys, re, collections, os
sys.path.insert(0, os.path.dirname(__file__))
R = r"D:\programas\EditorImpressao\.claude\worktrees\obra-juncao"
BASE, F1, OB0 = "66a91d44", "0c2ad709", "48f1e09c"
def git(*a, raw=False):
    r = subprocess.run(["git","-C",R,"-c","core.quotepath=off",*a],capture_output=True)
    return r.stdout if raw else r.stdout.decode("utf-8")
def tree(ref):
    d = {}
    for l in git("ls-tree","-r","-z",ref,raw=True).decode("utf-8").split("\0"):
        if l:
            m, p = l.split("\t",1); d[p] = m.split()[2]
    return d
tb, tf, to = tree(BASE), tree(F1), tree(OB0)
oh = tree("4666b538")
txt = open(R+r"\relatorios\juncao-dos-ramos-2026-11-30\inventario.md",encoding="utf-8").read()
def sec(a,b):
    i=txt.index(a); j=txt.index(b,i+5); return txt[i:j]
def rows(s):
    out=[]
    for l in s.splitlines():
        if l.startswith("| `"):
            c=[x.strip() for x in l.strip().strip("|").split(" | ")]; c[0]=c[0].strip("`"); out.append(c)
    return out
t1 = {c[0]:c for c in rows(sec("## Tabela 1","## Tabela 2"))}
def real(p):
    # o que houve de verdade (por soma)
    fb = "A" if p not in tb else ("M" if tf.get(p)!=tb[p] else "-")
    ob = "nada"
    if p in to or p in tb:
        if p not in to: ob="D"
        elif p not in tb: ob="A"
        elif to[p]!=tb[p]: ob="M"
    return fb, ob
def esperado(p):
    fb, ob = real(p)
    if ob=="nada": return "trazer igual"
    if tf.get(p)==to.get(p): return "não trazer (iguais)"
    return "juntar à mão"
semente = 20261130
random.seed(semente)
amostra = random.sample(sorted(t1), 20)
print("SEMENTE", semente); ok=0
for p in amostra:
    fb, ob = real(p); c = t1[p]; e = esperado(p)
    bate = (fb==c[1][0] and (ob==("nada" if c[2]=="nada" else c[2][0])) and e.split(" (")[0]==c[3] or (e.startswith("não trazer") and c[3]=="não trazer" and fb==c[1][0]))
    # a classificacao 'nao trazer' tb vale para m.txt (proposta) ; aqui so comparamos
    ok += bool(bate)
    print(("OK " if bate else "XX "), p, "| git fase-1:", fb, "obra:", ob, "| esperado:", e, "| inventario:", c[1], c[2], c[3])
print("amostra batendo:", ok, "/ 20")
# 3: todas as 1212 linhas pela soma
div=[]
for p,c in t1.items():
    fb,ob = real(p); e = esperado(p)
    if fb!=c[1][0] or ob!=("nada" if c[2]=="nada" else c[2][0]): div.append((p,"status",fb,ob,c[1],c[2]))
    elif c[3]=="trazer igual" and e!="trazer igual": div.append((p,"class",e,c[3]))
    elif c[3]=="juntar à mão" and e!="juntar à mão": div.append((p,"class",e,c[3]))
    elif c[3]=="não trazer" and not e.startswith("não trazer") and p!=".claude/m.txt": div.append((p,"class",e,c[3]))
print("divergencias nas 1212 (por soma):", div)
# 'trazer igual' com A cujo caminho ja existe em obra HEAD com outra soma?
print("trazer igual A e caminho ja existe na obra (HEAD):", [p for p,c in t1.items() if c[3]=="trazer igual" and c[1]=="A" and p in oh])
print("trazer igual M e obra HEAD != obra base:", [p for p,c in t1.items() if c[3]=="trazer igual" and p in tb and oh.get(p)!=tb[p]])
# 6: cópias de mesma soma em outro caminho
notas=[(p,c) for p,c in t1.items() if "já tem cópia de mesma soma" in c[4]]
print("linhas com copia (nota):", len(notas))
for p,c in notas:
    m = re.search(r"cópia de mesma soma em (.+?) \(", c[4]); q=m.group(1)
    print("  ", tf[p][:10]==to.get(q,"")[:10], p, "<->", q)
# copias reais de mesma soma na obra (pesquisa independente)
inv_soma=collections.defaultdict(list)
for p,s in to.items(): inv_soma[s].append(p)
reais=[(p,inv_soma[tf[p]]) for p,c in t1.items() if c[1]=="A" and tf[p] in inv_soma]
print("trazer igual A com mesma soma em algum caminho da obra (independente):", len(reais))
for p,l in reais: print("  ", p, "->", l[:3], "| nota:", "cópia" in t1[p][4])
# 7: nao trazer
for p,c in t1.items():
    if c[3]=="não trazer": print("NT", p, "| fase-1==obra:", tf.get(p)==to.get(p), "| obra tem:", p in to)
print("m.txt tamanho:", git("cat-file","-s",F1+":.claude/m.txt").strip())
