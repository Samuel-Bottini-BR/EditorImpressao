# as páginas de letra mais clara do PDF editado e quanto falta de tinta em relação à foto: fração da tinta da foto (local) que ficou branca
import sys,json,fitz,numpy as np,cv2
o,e,mp=sys.argv[1:4];D=150
do,de=fitz.open(o),fitz.open(e);m=json.load(open(mp));R=[]
def g(d,n):
    p=d[n-1].get_pixmap(dpi=D,colorspace=fitz.csGRAY);return np.frombuffer(p.samples,np.uint8).reshape(p.height,p.width)
for a,f,met in m:
    if met!="inteira":continue
    x=g(de,a);t=x[x<200]
    if t.size<2000:continue
    y=g(do,f);bg=cv2.medianBlur(cv2.resize(y,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),31);bg=cv2.resize(bg,(y.shape[1],y.shape[0])).astype(float)
    h=int(y.shape[0]*.05);w=int(y.shape[1]*.06);r=(y/np.maximum(bg,1))[h:-h,w:-w]
    R.append((a,round(float(np.percentile(t,20))),round(float((x<190).sum()/max(1,(r<.75).sum())),2)))
k=sorted(R,key=lambda z:-z[1])[:25];print("letra mais clara (pag, tom p20, tinta/foto):",k)
k=sorted(R,key=lambda z:z[2])[:25];print("menos tinta que a foto:",k)
print("mediana tom",np.median([z[1] for z in R]),"mediana razao",np.median([z[2] for z in R]))
