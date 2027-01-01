# fotofiltro.py <vol> <pág> <y0> <y1>: põe a foto do livro em cima do pedaço "Tirar o fundo" (última coluna) do mosaico de filtros, na mesma escala
import sys,fitz
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
v,n,y0,y1=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
m=Image.open(f"saida_edicao3c/comparar/obres-{v}-filtros-p{n:03d}.png").convert("RGB");w=m.width//5;t=m.crop((m.width-w,0,m.width,m.height))
p=fitz.open(f"D:/programas/EditorImpressao-arquivos/projetos-dos-livros/livros/obres-{v}.pdf")[n-1];r=p.rect;k=w/r.width
x=p.get_pixmap(matrix=fitz.Matrix(k,k),clip=fitz.Rect(0,r.height*y0,r.width,r.height*y1),alpha=False);a=Image.frombytes("RGB",(x.width,x.height),x.samples)
o=Image.new("RGB",(a.width+t.width+10,max(a.height,t.height)),"red");o.paste(a,(0,0));o.paste(t,(a.width+10,0));o.save(f"saida_edicao3c/comparar/foto-{v}-{n}.png");print(o.size)
