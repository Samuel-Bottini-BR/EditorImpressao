import sys,fitz
from PIL import Image,ImageDraw
pdf,out,ps,cols,dpi=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(",")],int(sys.argv[4]),int(sys.argv[5])
d=fitz.open(pdf); I=[]
for p in ps:
    x=d[p-1].get_pixmap(dpi=dpi); i=Image.frombytes("RGB",(x.width,x.height),x.samples)
    dd=ImageDraw.Draw(i); dd.rectangle((0,0,i.width-1,i.height-1),outline="red"); dd.text((i.width//2,4),f"p.{p}",fill="blue"); I.append(i)
w=max(i.width for i in I)+6; h=max(i.height for i in I)+6; r=-(-len(I)//cols)
c=Image.new("RGB",(w*cols,h*r),"gray")
for k,i in enumerate(I): c.paste(i,(k%cols*w,k//cols*h))
c.save(out); print(c.size)
