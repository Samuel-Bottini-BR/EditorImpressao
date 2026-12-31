# angulo das linhas no scan e no PDF, por linha: ajusta reta na base das letras
import sys, math
sys.path.insert(0, sys.argv[1])
import cv2, fitz, numpy as np
from lado_a_lado import metade, onde
from o_que_sumiu import cinza
S=sys.argv[2]; o,e=fitz.open(S+"/o.pdf"),fitz.open(S+"/e.pdf")
def linhas(g):
    b=(g<128).astype(np.uint8); k=25.4/150
    m=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((3,61),np.uint8))
    _,lab,s,_=cv2.connectedComponentsWithStats(m); r=[]
    for i,a in enumerate(s[1:],1):
        if a[2]*k>28 and 1.2<a[3]*k<8:
            q=(lab==i)&(b>0); xs=np.where(q.any(0))[0]
            # base: ultimo ponto por coluna em blocos, mediana
            pts=[]
            for x0 in range(xs[0],xs[-1],12):
                c=q[:,x0:x0+12]; ys=np.where(c.any(1))[0]
                if len(ys)>3: pts.append((x0+6,ys[-1]))
            if len(pts)<8: continue
            X,Y=np.array(pts,float).T
            for _ in range(4):
                p=np.polyfit(X,Y,1); d=np.abs(Y-np.polyval(p,X)); ok=d<=max(1.2,np.percentile(d,75)); X,Y=X[ok],Y[ok]
            r.append((round(a[1]*k),round(math.degrees(math.atan(p[0])),2)))
    return r
for n in map(int,sys.argv[3].split(',')):
    f,l=onde(n); a=linhas(cinza(o[f-1],metade(o[f-1],l))); b=linhas(cinza(e[n-1]))
    print(n,"scan med",round(float(np.median([v for _,v in a])),2) if a else None,"| PDF med",round(float(np.median([v for _,v in b])),2) if b else None, "| PDF linhas",b[:3],b[-3:])
