import hashlib,sys,glob,os
h=lambda p:hashlib.sha1(open(p,'rb').read()).hexdigest()
for a,b in(("registro-antes.csv","registro_edicao.csv"),("colunas-antes.csv","colunas_da_planilha.csv")):
    x=open("saida_edicao3c/"+a,'rb').read();y=open("D:/Livros para imprimir/"+b,'rb').read();print(b,"linhas antigas iguais:",y.startswith(x),"acrescentado:",y[len(x):].count(b"\n"))
v=glob.glob("D:/Livros para imprimir/Raimundo Lúlio/Obres de Ramon Lull/Volume %s/*.pdf"%sys.argv[1]);print(v,[h(i)==h(sys.argv[2]) for i in v])
