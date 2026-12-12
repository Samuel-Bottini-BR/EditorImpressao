from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=Path(__file__).parent; P=Path(r"D:\programas\EditorImpressao\relatorios\investigacao-previa-2026-12-11\prints")
L=lambda n:cv2.imdecode(np.fromfile(str(S/n),np.uint8),1); F=lambda t:ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",t)
def m(n,c,arq,tit):
    x0,y0,x1,y1=[int(v*2234/644) for v in c]; k=110/300
    def r(nome):
        a=L(nome)
        if "-110-" in nome: return cv2.resize(a[int(y0*k):int(y1*k),int(x0*k):int(x1*k)],(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC)
        return a[y0:y1,x0:x1]
    fs=[("O livro, como foi escaneado",(90,90,90),f"p{n}-300-cru.png",0),("A TELA HOJE: somem letras, pontos e acentos",(25,95,180),f"b-p{n}-110-com.png",1),
        ("TESTE na tela: sem as duas limpezas escondidas",(40,140,60),f"b-p{n}-110-semnada.png",0),("O PDF HOJE, com as duas limpezas",(200,110,10),f"b-p{n}-300-com.png",0)]
    W=max(x1-x0+60,1000); H=90+len(fs)*(85+y1-y0); o=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(o); d.text((20,24),tit,font=F(32),fill="black"); y=90
    for t,cor,a,red in fs:
        d.rectangle((0,y,W,y+48),fill=cor); d.text((20,y+9),t,font=F(27),fill="white"); y+=58
        o.paste(Image.fromarray(cv2.cvtColor(r(a),cv2.COLOR_BGR2RGB)),((W-(x1-x0))//2,y))
        if red: d.rectangle(((W-(x1-x0))//2-4,y-2,(W+(x1-x0))//2+4,y+y1-y0+2),outline=(220,0,0),width=5)
        y+=y1-y0+27
    o.save(P/arq)
m(41,(140,782,470,856),"letras-que-somem-p41.png","Na escola de Jesus, página 41, filtro Melhorar")
m(5,(190,575,420,715),"letras-que-somem-p5.png","Na escola de Jesus, página 5, filtro Melhorar")
