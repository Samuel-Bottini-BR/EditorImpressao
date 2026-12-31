"""Mosaico das fotos do pintar com régua em fração. Uso: vp.py saida.png antes|depois págs"""
import sys,ast
from PIL import Image,ImageDraw
from pathlib import Path
R=Path("saida_conserto/justo"); out=[]
for n in map(int,sys.argv[3:]):
    x,y,w,h=ast.literal_eval((R/f"pintar-p{n:03d}.txt").read_text())
    im=Image.open(R/f"pintar-p{n:03d}-{sys.argv[2]}.png").convert("RGB")
    k=im.width and 1
    q=Image.new("RGB",(w+60,h+40),(60,60,60)); q.paste(im.crop((x,y,x+w,y+h)),(50,20))
    d=ImageDraw.Draw(q); d.text((2,2),f"p{n}",fill="yellow")
    for i in range(0,51):
        yy=20+h*i/50; d.line((40,yy,50,yy),fill="yellow")
        if i%2==0: d.text((8,yy-5),f"{i/50:.2f}",fill="yellow")
        xx=50+w*i/50; d.line((xx,12,xx,20),fill="yellow")
        if i%5==0: d.text((xx-8,0),f"{i/50:.2f}",fill="yellow")
    out.append(q)
W=sum(q.width for q in out); H=max(q.height for q in out)
m=Image.new("RGB",(W,H)); x=0
for q in out: m.paste(q,(x,0)); x+=q.width
m.save(sys.argv[1])
