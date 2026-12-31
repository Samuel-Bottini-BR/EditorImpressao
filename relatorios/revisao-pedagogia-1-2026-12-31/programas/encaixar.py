"""Encaixa as paginas do PDF na foto e mostra giro, escala, numero de pontos que bateram e o filtro/ajustes de cada uma. Uso: encaixar.py <de> <ate>"""
import sys, numpy as np
from nucleo import *
P = paginas()
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    M, q = encaixe(n); p = P[n - 1]; assert p["folha"] + 0 >= 0
    if M is None: print(n, p["folha"], p["metade"], "SEM ENCAIXE", q); continue
    e = np.hypot(M[0, 0], M[1, 0]); g = np.degrees(np.arctan2(M[1, 0], M[0, 0]))
    print(n, p["folha"], p["metade"][:3], f"giro {g:+.2f} escala {e:.4f} pontos {q}", "forca", p["forca_preto"], "alertas", ",".join(p["alertas"]))
guardar()
