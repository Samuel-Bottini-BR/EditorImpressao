"""Conferente: (a) .html tem as mesmas linhas que o .md; (b) arquivos da 2a copia do plano que nao existem em docs/plano mas existem em outro lugar (mesma soma); (c) soltos."""
import re, subprocess, os, html
R=r"D:\programas\EditorImpressao\.claude\worktrees\obra-juncao"; D=R+r"\relatorios\juncao-dos-ramos-2026-11-30"
md=open(D+r"\inventario.md",encoding="utf-8").read(); h=open(D+r"\inventario.html",encoding="utf-8").read()
mdrows=[l for l in md.splitlines() if l.startswith("| `")]
print("linhas de tabela no .md:", len(mdrows), " <tr> no .html:", h.count("<tr"), " <td> primeira coluna com <code>:", len(re.findall(r"<tr><td><code>",h)))
cam_md=[re.match(r"\| `(.*?)` \|",l).group(1) for l in mdrows]
txt=html.unescape(h)
faltam=[c for c in cam_md if c not in txt]
print("caminhos do .md ausentes no .html:", len(faltam), faltam[:5])
print("tem overflow/rolagem:", "overflow" in h, " tamanho .html:", len(h))
# (b)
def tr(ref):
    out={}
    for l in subprocess.run(["git","-C",R,"ls-tree","-r","-z",ref],capture_output=True).stdout.decode().split("\0"):
        if l: m,p=l.split("\t",1); out[m.split()[2]]=p
    return out
sf, so = tr("0c2ad709"), tr("4666b538")
P2=r"D:\programas\EditorImpressao-arquivos\plano-24-09-2026"; ach=[]
for dp,_,fs in os.walk(P2):
    for f in fs:
        raw=open(os.path.join(dp,f),"rb").read()
        s=subprocess.run(["git","-C",R,"hash-object","--stdin"],input=raw,capture_output=True).stdout.decode().strip()
        if s in sf or s in so: ach.append((os.path.relpath(os.path.join(dp,f),P2), sf.get(s), so.get(s)))
print("2a copia com mesma soma em qualquer caminho de fase-1/obra:", len(ach))
for a in ach: 
    if not a[1] or not a[1].startswith("docs/plano/") or True: pass
print([a for a in ach if not (a[1] or "").startswith("docs/plano/"+a[0]) and not (a[2] or "").startswith("docs/plano/"+a[0])][:15])
import collections
fora=[a for a in ach if not any((x or "").replace("\\","/")=="docs/plano/"+a[0].replace("\\","/") for x in a[1:])]
print("2a copia: mesma soma so em OUTRO caminho (nao em docs/plano mesmo caminho):", len(fora))
print(collections.Counter((a[1] or a[2]).split("/")[0] for a in fora))
print([ (a[0],a[1] or a[2]) for a in fora][:6])
