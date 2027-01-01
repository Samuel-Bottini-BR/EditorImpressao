# compara dois PDFs página por página, ponto por ponto (72 pontos) e pelos bytes da imagem: diz as páginas diferentes
import sys,fitz,hashlib
a,b=fitz.open(sys.argv[1]),fitz.open(sys.argv[2]);D=[]
def h(d,p):return [hashlib.sha1(d.xref_stream_raw(i[0])).hexdigest() for i in p.get_images(full=True)],tuple(round(x,1) for x in p.rect),[tuple(round(v,1) for v in i["bbox"]) for i in p.get_image_info()]
for i in range(max(len(a),len(b))):
    if i>=len(a) or i>=len(b) or h(a,a[i])!=h(b,b[i]):D.append(i+1)
print(len(a),len(b),"diferentes:",D)
