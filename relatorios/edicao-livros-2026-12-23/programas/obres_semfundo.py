# semfundo.py <vol> <saida> <altura> pág ...: a foto em cima e, embaixo, a mesma página só com a camada da tinta (o que o Tirar o fundo deixa); só leitura
import sys,fitz,numpy as np
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
v,s,H=sys.argv[1],sys.argv[2],int(sys.argv[3]);d=fitz.open(f"D:/programas/EditorImpressao-arquivos/projetos-dos-livros/livros/obres-{v}.pdf");L=[]
for a in sys.argv[4:]:
    n,_,y=a.partition(":");n=int(n);y0,y1=map(float,(y or "0,1").split(","))
    p=d[n-1];r=p.rect;k=H/(r.height*(y1-y0));x=p.get_pixmap(matrix=fitz.Matrix(k,k),clip=fitz.Rect(0,r.height*y0,r.width,r.height*y1),alpha=False);A=Image.frombytes("RGB",(x.width,x.height),x.samples)
    B=Image.new("RGB",A.size,"white")
    for i in p.get_images(full=True):
        if not i[1]:continue
        c=fitz.Pixmap(d,i[0]);m=fitz.Pixmap(d,i[1]);c=fitz.Pixmap(fitz.csRGB,c) if c.n!=3 else c
        C=Image.frombytes("RGB",(c.width,c.height),c.samples);M=Image.frombytes("L",(m.width,m.height),m.samples)
        W,T=A.width,round(r.height*k);C=C.resize(M.size);F=Image.new("RGB",M.size,"white");F.paste(C,(0,0),M);F=F.resize((W,T),Image.LANCZOS);B=F.crop((0,round(T*y0),W,round(T*y0)+A.height))
    o=Image.new("RGB",(A.width+6,A.height*2+30),"red");o.paste(A,(0,24));o.paste(B,(0,A.height+30));ImageDraw.Draw(o).text((4,4),f"p. {n}",fill="white");L.append(o)
o=Image.new("RGB",(sum(i.width for i in L),max(i.height for i in L)));x=0
for i in L:o.paste(i,(x,0));x+=i.width
o.save(s);print(o.size)
