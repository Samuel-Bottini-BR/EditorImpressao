import fitz, statistics as st
L="D:/programas/EditorImpressao-arquivos/projetos-dos-livros/livros/"
import glob,os
for n in (1,2,3,4,5,6,7):
    c=[L+f"obres-{n}.pdf"]+glob.glob(L+f"*obres*{n}*.pdf")
    c=[x for x in c if os.path.exists(x)]
    if not c: print(n,"sem arquivo"); continue
    d=fitz.open(c[0]); w=[];h=[];g=[];x=[]
    for i in range(60,min(260,d.page_count)):
        b=[k for k in d[i].get_text("dict")["blocks"] if k["type"]==0]
        ls=[l for k in b for l in k["lines"]]
        if len(ls)<30: continue
        x0=st.median(l["bbox"][0] for l in ls); x1=st.median(l["bbox"][2] for l in ls)
        ys=sorted((l["bbox"][1]+l["bbox"][3])/2 for l in ls)
        dif=[b-a for a,b in zip(ys,ys[1:]) if b-a>4]
        w.append((x1-x0)/72*2.54); g.append(st.median(dif)/72*25.4); h.append((ys[-1]-ys[0])/72*2.54)
    print(n,os.path.basename(c[0]),"paginas",len(w),"largura da linha %.2f cm, entrelinha %.2f mm, altura %.2f cm"%(st.median(w),st.median(g),st.median(h)), "folha %.1f x %.1f"%(d[100].rect.width/72*2.54,d[100].rect.height/72*2.54))
