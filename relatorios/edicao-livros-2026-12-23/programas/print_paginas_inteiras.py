# página inteira lado a lado: trio.py <saida> <título> <linha> "<rótulo>|<pdf>|<pág>|<x0,x1>|<cor>"...
import sys,fitz
from PIL import Image,ImageDraw,ImageFont
f=lambda t:ImageFont.truetype("arialbd.ttf",t);K={"cinza":(90,90,90),"laranja":(200,100,0),"verde":(20,130,60),"azul":(30,90,170)}
c=[]
for v in sys.argv[4:]:
    t,p,n,x,k=v.split("|");pg=fitz.open(p)[int(n)-1];r=pg.rect;a,b=[float(z) for z in (x or "0,1").split(",")]
    q=pg.get_pixmap(dpi=150,colorspace=fitz.csRGB,clip=fitz.Rect(r.width*a,0,r.width*b,r.height));i=Image.frombytes("RGB",(q.width,q.height),q.samples)
    c.append((t,i.resize((round(i.width*1000/i.height),1000),Image.LANCZOS),K[k]))
W=sum(i.width+26 for _,i,_ in c);m=Image.new("RGB",(W,1170),"white");g=ImageDraw.Draw(m)
g.text((10,8),sys.argv[2],font=f(34),fill="black");g.text((10,54),sys.argv[3],font=f(22),fill="black");x=5
for t,i,k in c:
    g.rectangle((x,92,x+i.width+16,1154),fill=k);g.text((x+10,102),t,font=f(24),fill="white");m.paste(i,(x+8,144));x+=i.width+26
m.save(sys.argv[1]);print(m.size)
