"""Copia o original e o PDF editado do "Curso de oratória e retórica" para a pasta de rascunho da revisão (só lê os de origem;
o disco D: é lento). Os caminhos saem do registro_edicao.csv; só as colunas de caminho são mostradas.
Uso: python copiar_para_rascunho.py <pasta-de-rascunho>   -> o.pdf (original) e e.pdf (editado)
"""
import csv, os, shutil, sys

S = sys.argv[1]
os.makedirs(S, exist_ok=True)
with open(r'D:\Livros para imprimir\registro_edicao.csv', encoding='utf-8-sig') as f:
    for r in csv.reader(f):
        if 'Curso de oratória e retórica' in r[2]:
            print(r[1], '->', r[2])
            shutil.copyfile(r[1], os.path.join(S, 'o.pdf'))
            shutil.copyfile(r[2], os.path.join(S, 'e.pdf'))
for f in sorted(os.listdir(S)):
    print(f, os.path.getsize(os.path.join(S, f)))
