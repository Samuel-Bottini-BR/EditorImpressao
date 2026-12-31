# Mede receitas do Preto e branco (jeito, força, igualar a luz) nas páginas GUARDA["dpags"], numa CÓPIA da configuração de cada uma,
# com a nota do escolher_forca.py (parecença da letra com o scan, quadro a quadro). GUARDA["receitas"] = {rótulo: {campo: valor}}.
# Grava as notas em forcas/<nome>/receitas-<rodada>.json e, com GUARDA["gravar"], também as imagens pNNN-<rótulo>.png. Só olha.
import copy, json, sys, time
import cv2
import fitz
import numpy as np
from core import pipeline as PL
sys.path.insert(0, str(PROGRAMAS)) if "PROGRAMAS" in globals() else sys.path.insert(0, GUARDA["programas"])
import importlib, escolher_forca
importlib.reload(escolher_forca)
p = J.projeto
doc = fitz.open(p.caminho_entrada)
pasta = RASCUNHO / f"forcas/{GUARDA['nome']}"; pasta.mkdir(parents=True, exist_ok=True)
def cinza(img):
    a = np.asarray(img)
    return cv2.cvtColor(a, cv2.COLOR_BGR2GRAY) if a.ndim == 3 else a
saida = {}
ini = time.time()
for n in GUARDA["dpags"]:
    pg = p.paginas[n - 1]
    orig = cinza(PL.renderizar_com_filtro(doc, p, copy.deepcopy(pg), "original", dpi=p.qualidade_dpi)[0])
    if GUARDA.get("gravar"):
        cv2.imwrite(str(pasta / f"p{n:03d}-orig.png"), orig, [cv2.IMWRITE_PNG_COMPRESSION, 1])
    saida[n] = {}
    for rot, campos in GUARDA["receitas"].items():
        c = copy.deepcopy(pg)
        for k, v in campos.items():
            if not hasattr(c, k):
                raise AttributeError(k)
            setattr(c, k, v)
        a = cinza(PL.renderizar_com_filtro(doc, p, c, c.filtro, dpi=p.qualidade_dpi)[0])
        if a.shape != orig.shape:
            a = cv2.resize(a, orig.shape[::-1])
        saida[n][rot] = [[y, x, round(s, 4)] for (y, x), s in escolher_forca.notas(orig, a).items()]
        if GUARDA.get("gravar"):
            cv2.imwrite(str(pasta / f"p{n:03d}-{rot}.png"), a, [cv2.IMWRITE_PNG_COMPRESSION, 1])
        esperar(0.01)
arq = pasta / f"receitas-{GUARDA['rodada']}.json"
arq.write_text(json.dumps(saida))
escreva("medidas:", len(saida), "em", round(time.time() - ini, 1), "s", arq)
