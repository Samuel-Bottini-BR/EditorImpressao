"""Copia o original e o PDF editado de "Dicionário de pedagogia e puericultura - Volume I" para a pasta de rascunho da revisão (só lê os de origem; o disco
D: é lento). Os caminhos saem do registro_edicao.csv; só as colunas de caminho são mostradas. O registro tem uma linha para
cada cópia de origem: copia a primeira e diz se as outras são iguais byte a byte.
Uso: python copiar_para_rascunho.py <pasta-de-rascunho>   -> o.pdf (original) e e.pdf (editado)
"""
import csv, hashlib, os, shutil, sys

S = sys.argv[1]
os.makedirs(S, exist_ok=True)
sha = lambda c: hashlib.sha1(open(c, 'rb').read()).hexdigest()
with open(r'D:\Livros para imprimir\registro_edicao.csv', encoding='utf-8-sig') as f:
    linhas = [r for r in csv.reader(f) if 'Dicionário de pedagogia e puericultura - Volume I.pdf' in r[2]]
for r in linhas:
    print(r[1], '->', r[2], '| sha1 da origem', sha(r[1])[:12])
shutil.copyfile(linhas[0][1], os.path.join(S, 'o.pdf'))
shutil.copyfile(linhas[0][2], os.path.join(S, 'e.pdf'))
for f in sorted(os.listdir(S)):
    print(f, os.path.getsize(os.path.join(S, f)))
