"""A letra mais grossa em faixas vem do giro do Endireitar? Para cada página: o ângulo em que ela foi girada (pelo encaixe do PDF sobre o
scan), de quantos em quantos milímetros as faixas se repetem na medida do engrossou.py, e de quantos em quantos se repetiriam pela conta
(o PDF sai a 300 pontos por polegada, ponto de 0,0847 mm; girando de um ângulo a, a linha anda um ponto a cada 0,0847/tan(a) mm). Só lê.
Uso: python faixa_e_giro.py <pasta com o.pdf e e.pdf> [páginas separadas por vírgula ou 'todas']
"""
import math, os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrossou import linhas, nativa
from lado_a_lado import metade, onde
from o_que_sumiu import cinza, encaixe
S = sys.argv[1]; o, e = fitz.open(S + "/o.pdf"), fitz.open(S + "/e.pdf")
for n in (range(1, len(e) + 1) if len(sys.argv) < 3 or sys.argv[2] == "todas" else map(int, sys.argv[2].split(","))):
    f, l = onde(n); M, q = encaixe(cinza(e[n - 1]), cinza(o[f - 1], metade(o[f - 1], l)))
    if M is None or q < 15: print(n, "sem encaixe"); continue
    a = abs(math.degrees(math.atan2(M[1, 0], M[0, 0]))); r = linhas(o, e, n)
    if len(r) < 20: print(n, f"giro {a:.2f}", "poucas linhas"); continue
    y, t = np.array(r).T; t = t - t.mean(); per = np.arange(8, 80, .5)
    p = [abs(np.sum(t * np.exp(-2j * np.pi * y / k))) for k in per]; amp = max(r, key=lambda v: v[1])[1] / np.median([v[1] for v in r])
    print(n, f"giro {a:.2f} graus", f"mais grossa/meio {amp:.2f}", f"repete a cada {per[int(np.argmax(p))]:.1f} mm", f"pela conta {.0847 / math.tan(math.radians(a)):.1f} mm" if a > .02 else "sem giro")
