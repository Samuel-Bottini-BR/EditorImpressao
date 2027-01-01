# foto em cima, editada embaixo, a mesma faixa da mesma página, no mesmo tamanho: ladoalado.py <orig> <edit> <mapa> <saida> <dpi> pag:y0,y1 ...
import sys,json,fitz
from PIL import Image,ImageDraw,ImageFont
o,e,mp,s,D=sys.argv[1:6];do,de=fitz.open(o),fitz.open(e);m={a:f for a,f,_ in json.load(open(mp))};F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",18);L=[]
def t(d,n,y0,y1):
    p=d[n-1];r=p.rect;c=fitz.Rect(0,r.height*y0,r.width,r.height*y1);x=p.get_pixmap(dpi=int(D),clip=c,alpha=False);return Image.frombytes("RGB",(x.width,x.height),x.samples)
for a in sys.argv[6:]:
    n,y=a.split(":");n=int(n);y0,y1=map(float,y.split(","))
    for q,d,k in(("FOTO",do,m[n]),("PDF",de,n)):
        im=t(d,k,y0,y1);c=Image.new("RGB",(im.width,im.height+24),"#036" if q=="FOTO" else "#060");c.paste(im,(0,24));ImageDraw.Draw(c).text((4,1),f"{q} pag {k}",fill="white",font=F);L.append(c)
o=Image.new("RGB",(max(i.width for i in L),sum(i.height for i in L)),"#777");y=0
for i in L:o.paste(i,(0,y));y+=i.height
o.save(s);print(s,o.size)
