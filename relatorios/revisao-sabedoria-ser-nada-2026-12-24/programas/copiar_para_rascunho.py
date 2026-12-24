"""Copia o original (MFS-003) e os dois volumes editados do "A sabedoria do ser e do nada" para a pasta de rascunho da
revisão (só lê os de origem; o disco D: é lento). Uso: python copiar_para_rascunho.py
"""
import glob, shutil, os

S = r'C:\Users\fotog\AppData\Local\Temp\claude\s\407050757852\scratchpad\sabedoria'
os.makedirs(S, exist_ok=True)
o = glob.glob(r'D:\Livros para editar\Mario Ferreira dos Santos - Obras Completas\Mario Ferreira dos Santos - A Sabedoria do Ser e do Nada - Volumes I, II.pdf')[0]
shutil.copyfile(o, os.path.join(S, 'orig.pdf'))
base = r'D:\Livros para imprimir\M*rio Ferreira dos Santos\A sabedoria do ser e do nada'
shutil.copyfile(glob.glob(base + r'\Volume I\*.pdf')[0], os.path.join(S, 'v1.pdf'))
shutil.copyfile(glob.glob(base + r'\Volume II\*.pdf')[0], os.path.join(S, 'v2.pdf'))
for f in os.listdir(S):
    print(f, os.path.getsize(os.path.join(S, f)))
