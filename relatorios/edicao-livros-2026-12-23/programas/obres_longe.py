# páginas com alguma coisa impressa longe do resto (cabeçalho sobre um vão em branco, número no pé, enfeite): são as que um corte pode comer.
# uso: longe.py <arquivo do livro> <vão mínimo em fração da altura>  ->  nº: vão do alto, vão do pé
import sys,fitz,numpy as np,cv2
d=fitz.open(sys.argv[1]);v=float(sys.argv[2]);out=[]
for n,pg in enumerate(d,1):
    p=pg.get_pixmap(dpi=75,colorspace=fitz.csGRAY);g=np.frombuffer(p.samples,np.uint8).reshape(p.height,p.width)
    bg=cv2.medianBlur(g,41).astype(float);r=(g/np.maximum(bg,1))<.72;H,W=r.shape
    r=r[:, int(W*.08):int(W*.92)];k=r.sum(1)>=3;k[:int(H*.02)]=0;k[int(H*.98):]=0
    y=np.flatnonzero(k)
    if len(y)<8:continue
    f=[[y[0],y[0]]]
    for a in y[1:]:
        if a-f[-1][1]>H*.012:f.append([a,a])
        else:f[-1][1]=a
    f=[b for b in f if r[b[0]:b[1]+1].sum()>=25]
    if len(f)<2:continue
    c=(f[1][0]-f[0][1])/H
    if len(f)>2 and f[1][1]-f[1][0]<3: c=max(c,(f[2][0]-f[1][1])/H)
    b=(f[-1][0]-f[-2][1])/H
    if c>=v or b>=v:out.append((n,round(float(c),2),round(float(b),2)))
print(len(out));print(out)
