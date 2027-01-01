# print "o corte seguindo o conteúdo apaga o cabeçalho": foto (azul) | seguindo o conteúdo (laranja) | sem corte (verde), a parte de cima: perde_cabecalho.py <nome> <saida> "<título>" pag ...
import sys,json,fitz
from PIL import Image,ImageDraw,ImageFont
B="D:/programas/EditorImpressao-arquivos/projetos-dos-livros/livros/";L="saida_edicao3c/leve/";n=sys.argv[1];f=lambda t:ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",t)
o=fitz.open(B+n+".pdf");V=[]
for v in("conteudo","semcorte"):
    d=fitz.open(L+f"{n}-{v}.pdf");V.append((d,{q:a for a,q,_ in json.load(open(L+f"{n}-{v}.json"))}))
H=330;I=[];K=443/o[40].rect.width  # a mesma largura na tela em todo volume, para o círculo cair no cabeçalho
def im(p):
    r=p.rect;x=p.get_pixmap(matrix=fitz.Matrix(K,K),alpha=False);a=Image.frombytes("RGB",(x.width,x.height),x.samples);return a.crop((0,0,a.width,min(a.height,H)))
for k in map(int,sys.argv[4:]):
    P=[("a foto do livro","#1f5fbf",o[k-1]),("seguindo o conteúdo: o cabeçalho sumiu","#c05a00",V[0][0][V[0][1][k]-1]),("sem corte: o cabeçalho ficou","#1b7f3b",V[1][0][V[1][1][k]-1])]
    l=[]
    for j,(t,c,p) in enumerate(P):
        a=im(p);z=Image.new("RGB",(max(a.width,400)+8,H+34),c);z.paste(a,(4,30));d=ImageDraw.Draw(z);d.text((6,5),t,fill="white",font=f(17));
        if j!=1:d.ellipse([10,30+a.height*.08,a.width-6,30+a.height*.24],outline="red",width=3)
        l.append(z)
    w=Image.new("RGB",(sum(i.width for i in l)+20,H+64),"white");ImageDraw.Draw(w).text((4,4),f"página {k} do arquivo",fill="#b00000",font=f(18));x=0
    for i in l:w.paste(i,(x,28));x+=i.width+8
    I.append(w)
W=Image.new("RGB",(max(i.width for i in I),sum(i.height for i in I)+36),"white");ImageDraw.Draw(W).text((4,6),sys.argv[3],fill="black",font=f(20));y=36
for i in I:W.paste(i,(0,y));y+=i.height
W.save(sys.argv[2]);print(W.size)
