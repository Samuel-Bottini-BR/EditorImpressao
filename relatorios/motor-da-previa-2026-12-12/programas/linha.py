from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=Path(__file__).parent; T=S/"todas"; L=lambda p:cv2.imdecode(np.fromfile(str(p),np.uint8),1); F=lambda t:ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",t)
az,la,vm=(25,95,180),(200,110,10),(220,0,0)
fs=[("O PDF, como sai",la,T/"_pdf.png"),("Área de trabalho (página grande, duas lado a lado, antes / depois)",az,S/"l-110.png"),("Filtros em tela cheia",az,S/"l-150.png"),
    ("Automático e caderno",az,S/"l-180.png"),("Ver de perto",az,S/"l-220.png")]
x0,y0,x1,y1=[int(v*2234/644) for v in (140,782,470,856)]; W=x1-x0+60; H=80+len(fs)*(y1-y0+85)
o=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(o); d.text((20,20),"A mesma página 41, com o Melhorar, em cada tela",font=F(32),fill="black"); y=80
for t,c,p in fs:
    a=L(p); k=a.shape[1]/2234; c2=cv2.resize(a[int(y0*k):int(y1*k),int(x0*k):int(x1*k)],(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC)
    d.rectangle((0,y,W,y+46),fill=c); d.text((20,y+9),t,font=F(25),fill="white"); y+=54; o.paste(Image.fromarray(cv2.cvtColor(c2,cv2.COLOR_BGR2RGB)),(30,y)); y+=y1-y0+31
o.save(r"D:\programas\EditorImpressao\relatorios\motor-da-previa-2026-12-12\prints\a-mesma-pagina-em-cada-tela.png"); print(o.size)
