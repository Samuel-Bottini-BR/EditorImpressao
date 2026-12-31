"""Corte à mão: deixa os alvos do justo/alvos.json todos do mesmo tamanho, usando o número da página no pé (Pitágoras, 31/12).
Serve ao livro em que o número fica no meio do pé, entre colchetes: a caixa padrão é centrada no número e acaba nele; o alvo de cada
página é a soma da caixa do texto com a padrão (nunca corta texto; só cresce para dentro do branco). Assim a página de fim ou começo
de capítulo sai da altura das outras. Roda depois do texto_na_tela.py. Escreve alvos.json e diz as que fogem do padrão, para eu olhar.
Uso: python nivelar_pela_foto.py [<páginas a deixar de fora, ex. 2,3>]"""
import json
import sys

import cv2
import numpy as np

from lugares import RASCUNHO

FOLGA = 8
fora = set((sys.argv[1] if len(sys.argv) > 1 else "").split(","))
arq = RASCUNHO / "justo/alvos.json"
a = json.loads(arq.read_text(encoding="utf-8"))


def numero(n, d):
    """(centro x, pé y) do número entre colchetes, na foto; None se a última linha não é estreita e do meio."""
    x0, y0, x1, y1 = d["alvo"]
    g = cv2.cvtColor(cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png")), cv2.COLOR_BGR2GRAY)[y1 - FOLGA - 15:y1 - FOLGA + 3, x0:x1]
    f = cv2.medianBlur(g, 31).astype(int)
    xs = np.nonzero(((f - g > np.maximum(25, f * .2)) & (f > 90)).sum(axis=0) >= 2)[0]
    if len(xs) < 6 or not 12 <= xs.max() - xs.min() <= 40:
        return None
    return x0 + (xs.min() + xs.max()) / 2, y1


num = {n: numero(n, d) for n, d in a.items() if d.get("alvo")}
cheias = [n for n in num if num[n] and n not in fora]
W = float(np.median([a[n]["alvo"][2] - a[n]["alvo"][0] for n in cheias]))
H = float(np.median([a[n]["alvo"][3] - a[n]["alvo"][1] for n in cheias]))
print("padrão", W, H, "com número:", len(cheias), "sem número:", [n for n in num if not num[n]])
for n in cheias:
    d, (cx, pe) = a[n], num[n]
    f, v = d["folha"], d["alvo"]
    u = [min(v[0], cx - W / 2), min(v[1], pe - H), max(v[2], cx + W / 2), max(v[3], pe)]
    d["texto"] = v
    d["alvo"] = [int(max(u[0], f[0])), int(max(u[1], f[1])), int(round(min(u[2], f[2]))), int(min(u[3], f[3]))]
    L, A = d["alvo"][2] - d["alvo"][0], d["alvo"][3] - d["alvo"][1]
    if L > W + 8 or A > H + 8 or L < W - 4 or A < H - 4:
        print(f"p. {n}: {L} x {A} (texto {v[2] - v[0]} x {v[3] - v[1]})")
arq.write_text(json.dumps(a, indent=0), encoding="utf-8")
