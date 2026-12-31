"""Mede, para cada pagina do PDF editado, quanto o texto andou em relacao ao scan, e os riscos deitados.

Uso: python deslocamento.py <pasta com o.pdf e e.pdf> <saida.csv>
Como: um pedaco do meio do texto do scan e procurado na pagina editada (cv2.matchTemplate, 60 pontos).
dy/dx = posicao no editado menos posicao no scan, em mm. Num par (par esquerda, impar direita), a diferenca
entre os dois dy e o desalinhamento que a edicao criou. risco_alto / risco_pe = comprimento em mm da maior linha
deitada de tinta nos 30 mm de cima e de baixo. So le; nao grava nada nos livros.
"""
import csv, os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import onde
D = 60; MM = 25.4 / D
def cinza(pg, dpi):
    p = pg.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    return np.frombuffer(p.samples, np.uint8).reshape(p.h, p.stride)[:, :p.w].copy()
def risco(faixa):
    """Maior sequencia deitada de tinta (aceita 1 grau de inclinacao: engrossa 3 pontos na altura)."""
    t = cv2.dilate((faixa < 128).astype(np.uint8), np.ones((5, 1), np.uint8)); m = 0
    for l in t:
        z = np.flatnonzero(np.diff(np.r_[0, l, 0])); 
        if len(z): m = max(m, int((z[1::2] - z[::2]).max()))
    return m
def main():
    pasta, sai = sys.argv[1:3]
    o = fitz.open(f"{pasta}/o.pdf"); e = fitz.open(f"{pasta}/e.pdf"); L = []
    for n in range(1, len(e) + 1):
        f = onde(n)[0]; im = cinza(o[f - 1], D); w = im.shape[1]; m = w // 2
        im = im[:, :m] if n % 2 == 0 else im[:, m:]
        ed = cinza(e[n - 1], D); h, w = im.shape
        y0, y1, x0, x1 = int(h * .13), int(h * .45), int(w * .2), int(w * .75)
        alvo = im[y0:y1, x0:x1]
        if (alvo < 128).mean() < .004: y0, y1 = int(h * .3), int(h * .8); alvo = im[y0:y1, x0:x1]
        q = dy = dx = float("nan")
        if (alvo < 128).mean() >= .004 and all(a < b for a, b in zip(alvo.shape, ed.shape)):
            r = cv2.matchTemplate(cv2.GaussianBlur(ed, (3, 3), 0), cv2.GaussianBlur(alvo, (3, 3), 0), cv2.TM_CCOEFF_NORMED)
            _, q, _, (px, py) = cv2.minMaxLoc(r); dy = (py - y0) * MM; dx = (px - x0) * MM
        g = cinza(e[n - 1], 150); k = 25.4 / 150; b = int(30 / k)
        L.append([n, f"{q:.2f}", f"{dy:.1f}", f"{dx:.1f}", f"{risco(g[:b]) * k:.0f}", f"{risco(g[-b:]) * k:.0f}"])
    with open(sai, "w", newline="") as a: csv.writer(a).writerows([["p", "q", "dy", "dx", "risco_alto", "risco_pe"]] + L)
    d = {l[0]: l for l in L}
    print("PARES (dy esq - dy dir) acima de 2 mm:")
    for n in range(2, len(e), 2):
        a, b = d[n], d[n + 1]; x = float(a[2]) - float(b[2])
        if min(float(a[1]), float(b[1])) > .5 and abs(x) > 2: print(f"  {n}|{n+1}: {x:+.1f}  (dy {a[2]} / {b[2]}, q {a[1]}/{b[1]})")
    print("RISCO EM CIMA:", [(l[0], l[4]) for l in L if int(l[4]) >= 20])
    print("RISCO NO PE:", [(l[0], l[5]) for l in L if int(l[5]) >= 20])
    print("sem medida:", [l[0] for l in L if not float(l[1]) > .5])
    s = sorted(float(l[2]) for l in L if float(l[1]) > .5); print("dy mediana", s[len(s)//2], "min/max", s[0], s[-1])
main()
