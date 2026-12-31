"""Compara, em cada pagina, o branco entre o texto e a linha em que a folha foi dividida (no scan) com o branco entre o texto e a
beirada de dentro (no PDF). Se os dois sao quase iguais, a pagina encostou na linha da divisao: nao havia mais papel daquele lado.
So le. Uso: python texto_perto_da_dobra.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> [paginas, por virgula]
"""
import csv, json, os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import MM, cinza, encaixe


def main(pasta, projeto, quais=""):
    o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf")
    P = [p for p in json.load(open(projeto, encoding="utf-8"))["paginas"] if not p.get("apagada")]
    lug = {int(q["p"]): q for q in csv.DictReader(open(f"{pasta}/lugar_papel.csv"))}
    for n in ([int(v) for v in quais.split(",")] if quais else sorted(lug)):
        f, l = onde(n); pg = o[f - 1]; r = metade(pg, l); sc = cinza(pg, r); ed = cinza(e[n - 1]); M, q = encaixe(ed, sc)
        if M is None or q < 15: print(n, "sem encaixe"); continue
        dentro = float(lug[n]["dir"] if l == "esq" else lug[n]["esq"]); y = (float(lug[n]["alto"]) + float(lug[n]["pe"])) / 2
        x = (M @ np.array([dentro / MM, y / MM, 1]))[0] * MM + r.x0 * 25.4 / 72
        div = P[n - 1]["geometria_das_zonas"]["corte"] * pg.rect.width * 25.4 / 72
        larg = ed.shape[1] * MM; mao = "mao" if P[n - 1].get("mexida_a_mao") else "auto"
        print(n, mao, "scan: texto a %.1f mm da divisao | PDF: a %.1f mm da beirada de dentro" % (abs(div - x), larg - dentro if l == "esq" else dentro))


if __name__ == "__main__": main(*sys.argv[1:])
