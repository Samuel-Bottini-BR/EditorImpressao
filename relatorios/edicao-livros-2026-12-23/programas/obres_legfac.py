# print de legibilidade da página que ficou no filtro Original: legfac.py <volume> <variante> <pág PDF> <y0> <y1> <n> "<o que é>"
import json,sys,subprocess,copy
v,var,p,y0,y1,n,q=sys.argv[1:8];L="relatorios/edicao-livros-2026-12-23/programas/";c=copy.deepcopy(json.load(open(L+f"legib/obres-{v}.json",encoding="utf-8"))[0])
m={a:f for a,f,_ in json.load(open(f"saida_edicao3c/mapas/obres-{v}-{var}.json"))};p=int(p)
c.update(nome=f"obres-{v}-{n}",oque=q,pag_orig=m[p],pag_final=p,final=f"pdfs/obres-{v}-{var}.pdf",onde_orig=f"folha {m[p]}, inteira",zoom_orig=[.04,float(y0),.96,float(y1)],caminho="endireitada, sem corte, filtro Original com o fundo de volta (só nesta página), Margens iguais 10/5/10/5 mm (onde estava na página)")
a=L+f"legib/obres-{v}-{n}-original.json";json.dump([c],open(a,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,L+"legibilidade.py","--casos",a],check=True)
