# uso: trechos.py <pdf> <saida.png> <altura px> <col> n[:x0,y0,x1,y1] ...
import sys,fitz
from PIL import Image,ImageDraw,ImageFont
pdf,sai,alt,col=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
d=fitz.open(pdf);F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",18);ims=[]
for a in sys.argv[5:]:
    n,_,r=a.partition(":");n=int(n);pg=d[n-1];R=pg.rect
    if r:
        x0,y0,x1,y1=map(float,r.split(","));R=fitz.Rect(R.width*x0,R.height*y0,R.width*x1,R.height*y1)
    z=alt/R.height;p=pg.get_pixmap(matrix=fitz.Matrix(z,z),clip=R,alpha=False)
    im=Image.frombytes("RGB",(p.width,p.height),p.samples);c=Image.new("RGB",(im.width+6,alt+26),"#777");c.paste(im,(3,23));ImageDraw.Draw(c).text((4,1),str(n),fill="yellow",font=F);ims.append(c)
L=[ims[i:i+col] for i in range(0,len(ims),col)]
W=max(sum(i.width for i in l) for l in L);o=Image.new("RGB",(W,sum(max(i.height for i in l) for l in L)),"#777");y=0
for l in L:
    x=0
    for i in l:o.paste(i,(x,y));x+=i.width
    y+=max(i.height for i in l)
o.save(sai);print(sai,o.size)
