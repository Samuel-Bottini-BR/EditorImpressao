# Desenha as páginas GUARDA["dpags"] em vários valores da "Força do preto" (GUARDA["dforcas"]), numa CÓPIA da configuração de cada
# página, e grava em RASCUNHO/forcas/<nome>/pNNN-fNN.png, mais a página "no livro" (pNNN-orig.png). Só olha: o livro não muda.
# Serve ao escolher_forca.py (Ontologia, 31/12: a mancha de umidade pede força baixa, a sombra da lombada pede força alta).
import copy
import cv2
import fitz
import numpy as np
from core import pipeline as PL
p = J.projeto
doc = fitz.open(p.caminho_entrada)
pasta = RASCUNHO / f"forcas/{GUARDA['nome']}"; pasta.mkdir(parents=True, exist_ok=True)
feitas = 0
for n in GUARDA["dpags"]:
    pg = p.paginas[n - 1]
    for f in ["orig"] + list(GUARDA["dforcas"]):
        arq = pasta / f"p{n:03d}-{f if f == 'orig' else 'f%02d' % f}.png"
        c = copy.deepcopy(pg)
        if f != "orig":
            c.forca_preto = f
        img, _m = PL.renderizar_com_filtro(doc, p, c, "original" if f == "orig" else c.filtro, dpi=p.qualidade_dpi)
        a = np.asarray(img)
        if a.ndim == 3:
            a = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
        cv2.imwrite(str(arq), a, [cv2.IMWRITE_PNG_COMPRESSION, 1])
        feitas += 1
    esperar(0.02)
escreva("desenhadas:", feitas)
