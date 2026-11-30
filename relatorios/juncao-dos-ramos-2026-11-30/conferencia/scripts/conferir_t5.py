"""Conferente: tabela 5 (segunda copia do plano) pela soma do git. Soma 'crua' e soma com fim de linha normalizado."""
import subprocess, os, collections
R = r"D:\programas\EditorImpressao\.claude\worktrees\obra-juncao"
P2 = r"D:\programas\EditorImpressao-arquivos\plano-24-09-2026"
def git(*a, inp=None):
    return subprocess.run(["git","-C",R,"-c","core.quotepath=off",*a],input=inp,capture_output=True).stdout
def tree(ref):
    d={}
    for l in git("ls-tree","-r","-z",ref,"--","docs/plano").decode("utf-8").split("\0"):
        if l: m,p=l.split("\t",1); d[p[len("docs/plano/"):]]=m.split()[2]
    return d
tf, to = tree("0c2ad709"), tree("4666b538")
def hsh(b): return git("hash-object","--stdin",inp=b).decode().strip()
def blob(ref,p): return git("cat-file","blob",f"{ref}:docs/plano/{p}")
txt=open(R+r"\relatorios\juncao-dos-ramos-2026-11-30\inventario.md",encoding="utf-8").read()
s=txt[txt.index("## Tabela 5"):txt.index("## Resultado")]
inv={}
for l in s.splitlines():
    if l.startswith("| `"):
        c=[x.strip() for x in l.strip().strip("|").split(" | ")]; inv[c[0].strip("`")]=c[1:]
arqs=[]
for dp,_,fs in os.walk(P2):
    for f in fs: arqs.append(os.path.relpath(os.path.join(dp,f),P2).replace("\\","/"))
print("arquivos na segunda copia:", len(arqs), " na tabela:", len(inv), " mesmos nomes:", set(arqs)==set(inv))
def estado(a, ref, tr, norm_f):
    if a not in tr: return "não existe"
    b=blob(ref,a)
    if tr[a]==hsh(raw): return "igual"
    n=lambda x: x.replace(b"\r\n",b"\n")
    if hsh(n(b))==hsh(n(raw)): return "igual (só fim de linha)"
    return "diferente"
cont=collections.Counter(); div=[]
for a in sorted(arqs):
    raw=open(os.path.join(P2,a),"rb").read()
    e1=estado(a,"0c2ad709",tf,0); e2=estado(a,"4666b538",to,0)
    c=inv.get(a); cont[(e1,e2)]+=1
    if c is None or c[0]!=e1 or c[1]!=e2: div.append((a,(e1,e2),c))
print("divergencias:", len(div)); [print("  ",d) for d in div[:20]]
print(cont)
for a in ["DECISOES.md","ESTADO-ATUAL.md","PLANO-DEFINITIVO.md"]: print(a, inv[a])
