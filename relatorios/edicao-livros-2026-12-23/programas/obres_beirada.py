# print do risco da beirada: a página inteira em cima (pequena) e, do lado, o risco ampliado, com contorno vermelho: beirada.py <pdf> <saida> <título> pag:lado:y0,y1 ...
import sys,fitz
from PIL import Image,ImageDraw,ImageFont
d=fitz.open(sys.argv[1]);f=lambda t:ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",t);L=[]
def im(p,dpi,c=None):
    x=p.get_pixmap(dpi=dpi,clip=c,alpha=False);return Image.frombytes("RGB",(x.width,x.height),x.samples)
for a in sys.argv[4:]:
    n,l,y=a.split(":");n=int(n);y0,y1=map(float,y.split(","));p=d[n-1];r=p.rect
    x0,x1=(0,.16) if l=="E" else (.84,1)
    A=im(p,75);ImageDraw.Draw(A).rectangle([A.width*x0,A.height*y0,A.width*x1-1,A.height*y1],outline="red",width=3)
    b=im(p,200,fitz.Rect(r.width*x0,r.height*y0,r.width*x1,r.height*y1));b=b.resize((int(b.width*A.height/b.height),A.height))
    c=Image.new("RGB",(A.width+b.width+14,A.height+34),"#036");c.paste(A,(2,32));c.paste(b,(A.width+8,32));ImageDraw.Draw(c).text((6,5),f"página {n} do PDF",fill="white",font=f(20));L.append(c)
W=sum(i.width for i in L)+6*len(L);o=Image.new("RGB",(W,L[0].height+46),"white");ImageDraw.Draw(o).text((8,10),sys.argv[3],fill="black",font=f(22));x=0
for i in L:o.paste(i,(x,46));x+=i.width+6
o.save(sys.argv[2]);print(o.size)
