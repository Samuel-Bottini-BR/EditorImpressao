"""Copia os dois originais e os dois volumes editados da "Análise de temas sociais" (II e III) para a pasta de rascunho da
revisão (só lê os de origem; o disco D: é lento). Os caminhos saem do registro_edicao.csv (só as colunas de caminho).
Uso: python copiar_para_rascunho.py <pasta-de-rascunho>   -> o2.pdf, e2.pdf (volume II), o3.pdf, e3.pdf (volume III)
"""
import csv, os, shutil, sys

S = sys.argv[1]
os.makedirs(S, exist_ok=True)
with open(r'D:\Livros para imprimir\registro_edicao.csv', encoding='utf-8-sig') as f:
    for r in csv.reader(f):
        if 'Análise de temas sociais' in r[2]:
            v = '3' if 'Volume III' in r[2] else '2'
            shutil.copyfile(r[1], os.path.join(S, f'o{v}.pdf'))
            shutil.copyfile(r[2], os.path.join(S, f'e{v}.pdf'))
for f in sorted(os.listdir(S)):
    print(f, os.path.getsize(os.path.join(S, f)))
