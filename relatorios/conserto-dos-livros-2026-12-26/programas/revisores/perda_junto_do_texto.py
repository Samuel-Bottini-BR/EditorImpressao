"""Em todas as paginas: tinta do scan que nao chegou ao PDF e esta a menos de 6 mm do texto que chegou (a sombra da dobra e as letras da
pagina vizinha ficam mais longe). Nao esconde a faixa da dobra, como faz o o_que_sumiu.py. So le. O que listar, olhar.
Uso: python perda_junto_do_texto.py <pasta com o.pdf e e.pdf>
Copiado do ramo revisao-problema-social-2026-12-26 (26/12); mudado só: a ligação vem do lado_a_lado.py desta pasta, começa na p. 1
e pula as em branco.
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import MM, cinza, encaixe


def main(pasta):
    o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf"); limpas = 0
    for n in range(1, len(e) + 1):
        f, l = onde(n)
        if not f: continue
        sc = cinza(o[f - 1], metade(o[f - 1], l)); ed = cinza(e[n - 1]); h, w = sc.shape
        M, q = encaixe(ed, sc)
        if M is None or q < 15: print(f"p. {n}: sem encaixe ({q}); olhar"); continue
        v = cv2.warpAffine((ed < 140).astype(np.uint8), M, (w, h)); t = ((sc < 128) & (cv2.dilate(v, np.ones((9, 9), np.uint8)) == 0)).astype(np.uint8)
        k = int(12 / MM) | 1; perto = cv2.dilate(cv2.morphologyEx(v, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), np.ones((k, k), np.uint8))
        # so os pontos perdidos que estao mesmo perto do texto (e nao a caixa em volta: o risco do alto e a sombra formam um "L")
        _, _, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(t * perto, np.ones((3, 3), np.uint8)))
        r = [(round(x * MM), round(y * MM), round(c * MM, 1), round(d * MM, 1)) for x, y, c, d, _ in st[1:] if max(c, d) * MM > .8]
        limpas += not r
        if r: print(f"p. {n}: (x, y, larg, alt mm)", r[:8], f"... {len(r)}" if len(r) > 8 else "")
    print("paginas sem nada perdido junto do texto:", limpas)


if __name__ == "__main__":
    main(sys.argv[1])
