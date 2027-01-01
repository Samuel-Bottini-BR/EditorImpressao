# escreve.py <linha do plano> <arquivo dos passos> <arquivo do diário>: põe os passos do livro no ONDE-PAREI (antes da Continuação 5),
# risca a linha do plano e acrescenta a seção no diário; recusa se a seção já existir
import sys
R="relatorios/edicao-livros-2026-12-23/"
li,pp,dd=sys.argv[1:4];o=open(R+"ONDE-PAREI.md",encoding="utf-8",newline="").read();nl="\r\n" if "\r\n" in o else "\n"
P=open(pp,encoding="utf-8").read().strip();D=open(dd,encoding="utf-8").read().strip()
M="## Continuação 5 de 31/12/2026";t=P.split("\n")[0]
assert o.count(M)==1 and t not in o and o.count("[ ] "+li)==1,(o.count(M),t in o,o.count("[ ] "+li))
o=o.replace(M,P.replace("\n",nl)+nl+nl+M).replace("[ ] "+li,"[x] "+li)
d=open(R+"diario.md",encoding="utf-8",newline="").read();n2="\r\n" if "\r\n" in d else "\n";assert D.split("\n")[0] not in d
open(R+"ONDE-PAREI.md","w",encoding="utf-8",newline="").write(o);open(R+"diario.md","w",encoding="utf-8",newline="").write(d.rstrip()+n2+n2+D.replace("\n",n2)+n2);print("escrito")
