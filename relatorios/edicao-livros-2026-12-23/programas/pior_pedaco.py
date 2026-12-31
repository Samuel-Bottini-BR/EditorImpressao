# o pior pedaço de cada página no preto e branco, ao lado da letra em cinza (mesma página, dois PDFs)
import sys,fitz,cv2,json; import numpy as np
sys.path.insert(0,"relatorios/edicao-livros-2026-12-23/programas")
from escolher_forca import notas
D="D:/programas/EditorImpressao-arquivos/projetos-dos-livros/pdfs/"
a=fitz.open(D+"ontologia-cinza.pdf");b=fitz.open(D+"ontologia-conteudo3.pdf")
def im(d,i):
    x=d[i].get_pixmap(dpi=300,colorspace=fitz.csGRAY);return np.frombuffer(x.samples,np.uint8).reshape(x.height,x.stride)[:,:x.width]
r={}
for i in range(len(a)):
    o,p=im(a,i),im(b,i)
    h,w=min(o.shape[0],p.shape[0]),min(o.shape[1],p.shape[1]);s=notas(o[:h,:w],p[:h,:w])
    if len(s)<20: continue
    v=sorted(s.items(),key=lambda t:t[1]);k=max(1,len(v)//10)
    r[i+1]=(float(np.mean([t[1] for t in v[:k]])),[int(z) for z in v[k//2][0]],[int(z) for z in v[0][0]])
json.dump(r,open("saida_edicao3b/rasc/pior.json","w"))
q=sorted(r,key=lambda n:-r[n][0]);print(len(q),[(n,round(r[n][0],2)) for n in q[::12]])
fs=[]
for n in q[::21][:12]:
    y,x=r[n][2];o,p=im(a,n-1),im(b,n-1);x0=max(0,min(x-300,o.shape[1]-720));c=[]
    for t in (o,p): c.append(cv2.copyMakeBorder(cv2.resize(t[max(0,y-20):y+140,x0:x0+720],None,fx=1.6,fy=1.6,interpolation=3),4,4,4,4,0,value=120))
    c[0]=cv2.resize(c[0],c[1].shape[::-1]);l=np.hstack(c);cv2.putText(l,f"{n} {r[n][0]:.2f}",(10,30),0,.9,0,2);fs.append(l)
w=min(f.shape[1] for f in fs);cv2.imwrite("saida_edicao3b/rasc/pior.png",np.vstack([f[:,:w] for f in fs]))
