# mosaico da amostra leve (72 pontos) com o nº da página do programa: amostra.py <leve.pdf> <leve.json> <saida-base> <colunas> <por imagem>
import sys,json,fitz
from PIL import Image,ImageDraw,ImageFont
d=fitz.open(sys.argv[1]);m=json.load(open(sys.argv[2]));c=int(sys.argv[4]);q=int(sys.argv[5]);F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",18);I=[]
for a,f,k in m:
    p=d[a-1].get_pixmap(dpi=42,alpha=False);im=Image.frombytes("RGB",(p.width,p.height),p.samples);x=Image.new("RGB",(im.width+6,im.height+24),"#555");x.paste(im,(3,21));ImageDraw.Draw(x).text((4,0),str(f),fill="yellow",font=F);I.append(x)
for g in range(0,len(I),q):
    L=[I[g:g+q][i:i+c] for i in range(0,len(I[g:g+q]),c)];W=max(sum(i.width for i in l) for l in L);o=Image.new("RGB",(W,sum(max(i.height for i in l) for l in L)),"#555");y=0
    for l in L:
        x=0
        for i in l:o.paste(i,(x,y));x+=i.width
        y+=max(i.height for i in l)
    s=f"{sys.argv[3]}-{g//q+1}.png";o.save(s);print(s,o.size,len(I[g:g+q]))
