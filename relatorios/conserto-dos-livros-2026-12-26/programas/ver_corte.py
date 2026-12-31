"""Mosaico das fotos da ferramenta Cortar com o corte de hoje (azul) e o alvo novo (vermelho), se houver (justo/alvos.json).
Uso: python ver_corte.py <saida.png> <páginas do programa, com vírgula> [colunas] [zoom: tudo | C | B | E | D]
O zoom mostra só uma ponta da folha (cima, baixo, esquerda, direita), ampliada, para ver o defeito da beirada. Só lê."""
import json
import sys

import cv2
import numpy as np

from lugares import RASCUNHO
from mexer_lado_comum import folha_na_tela

saida, pags = sys.argv[1], sys.argv[2].split(",")
col = int(sys.argv[3]) if len(sys.argv) > 3 else 6
zoom = sys.argv[4] if len(sys.argv) > 4 else "tudo"
hoje = json.loads((RASCUNHO / "justo/hoje.json").read_text(encoding="utf-8"))
arq = RASCUNHO / "justo/alvos.json"
alvos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
figs = []
for n in pags:
    im = cv2.imread(str(RASCUNHO / f"justo/tela-p{int(n):03d}.png"))
    h = hoje[n]
    x0, y0, x1, y1 = folha_na_tela(im, h)
    if h["corte"]:
        a, b, c, d = h["corte"]
        w, t = x1 - x0, y1 - y0
        cv2.rectangle(im, (int(x0 + a * w), int(y0 + b * t)), (int(x0 + c * w), int(y0 + d * t)), (255, 60, 0), 1)
    if n in alvos and "alvo" in alvos[n]:
        q = alvos[n]["alvo"]
        cv2.rectangle(im, (q[0], q[1]), (q[2], q[3]), (0, 0, 255), 1)
        if "texto" in alvos[n]:                      # a caixa do texto que o corte_limpo.py achou, em verde
            r = alvos[n]["texto"]
            cv2.rectangle(im, (r[0], r[1]), (r[2], r[3]), (0, 170, 0), 1)
    m = 8
    im = im[max(0, y0 - m):y1 + m, max(0, x0 - m):x1 + m]
    A, L = im.shape[:2]
    if zoom != "tudo":
        im = {"C": im[:A // 5], "B": im[-A // 5:], "E": im[:, :L // 4], "D": im[:, -L // 4:]}[zoom]
        im = cv2.resize(im, None, fx=1.6, fy=1.6, interpolation=cv2.INTER_CUBIC)
    im = cv2.copyMakeBorder(im, 22, 4, 4, 4, cv2.BORDER_CONSTANT, value=(120, 120, 120))
    cv2.putText(im, f"prog {n}", (6, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
    figs.append(im)
A, L = max(i.shape[0] for i in figs), max(i.shape[1] for i in figs)
figs = [cv2.copyMakeBorder(i, 0, A - i.shape[0], 0, L - i.shape[1], cv2.BORDER_CONSTANT, value=(120, 120, 120)) for i in figs]
while len(figs) % col:
    figs.append(np.full_like(figs[0], 120))
mos = np.vstack([np.hstack(figs[i:i + col]) for i in range(0, len(figs), col)])
cv2.imwrite(saida, mos)
print(saida, mos.shape)
