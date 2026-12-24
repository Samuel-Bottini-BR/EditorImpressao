"""Copia o original e as duas versões editadas do "Aristóteles e as mutações" para a pasta de rascunho da revisão
(só lê os de origem; o disco D: é lento). Uso: python copiar_para_rascunho.py
"""
import glob, shutil, os

S = r'C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\aris'
os.makedirs(S, exist_ok=True)
o = glob.glob(r'D:\Livros para editar\Mario Ferreira dos Santos - Obras Completas\2) Filosofia M*dia\6) M*Arist*.pdf')[0]
shutil.copyfile(o, os.path.join(S, 'orig.pdf'))
for f in glob.glob(r'D:\Livros para imprimir\M*rio Ferreira dos Santos\Arist*\*.pdf'):
    shutil.copyfile(f, os.path.join(S, 'fio.pdf' if 'tirado' in f else 'ed.pdf'))
for f in os.listdir(S):
    print(f, os.path.getsize(os.path.join(S, f)))
