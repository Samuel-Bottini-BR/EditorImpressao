# riscos em pé perto da beirada, com limite de comprimento mais baixo: nº, lado, cm, posição
import sys,fitz,numpy as np,json
d=fitz.open(sys.argv[1]);mn=float(sys.argv[2]);D=100;out=[]
def run(m):
    b=np.zeros(m.shape[1],int);c=b.copy();
    for r in m:
        c=np.where(r,c+1,0);b=np.maximum(b,c)
    return b
for i,pg in enumerate(d):
    p=pg.get_pixmap(dpi=D,colorspace=fitz.csGRAY);g=np.frombuffer(p.samples,np.uint8).reshape(p.height,p.width)
    m=g<200; m=m|np.roll(m,1,1)|np.roll(m,-1,1)
    k=int(g.shape[1]*0.13)
    for lado,s in (("E",m[:,:k]),("D",m[:,-k:])):
        r=run(s).max()/D*2.54
        if r>=mn: out.append((i+1,lado,round(float(r),1)))
print(len({o[0] for o in out}),"páginas");print(out)
