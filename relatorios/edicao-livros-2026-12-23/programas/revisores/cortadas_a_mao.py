"""As 40 paginas cortadas a mao por quem editou: a metade do scan com a tinta que NAO chegou ao PDF pintada de vermelho (o resto em
cinza), oito por folha, para ver de uma vez se o corte tirou letra, cabecalho ou numero. So le os PDFs; grava as folhas em <saida>.
A lista das 40 saiu do projeto guardado (paginas com "cortar" feito a mao); usa o encaixe do o_que_sumiu.py, sem esconder nenhuma faixa.
Uso: python cortadas_a_mao.py <pasta com o.pdf e e.pdf> <saida>
Copiado do ramo revisao-problema-social-2026-12-26 (26/12); mudado só: a ligação vem do lado_a_lado.py desta pasta, começa na p. 1
e pula as em branco, e a lista das cortadas à mão sai do projeto.
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import a_mao, metade, onde
from o_que_sumiu import cinza, encaixe
QUAIS = a_mao()


def sumido(o, e, n):
    f, l = onde(n); sc = cinza(o[f - 1], metade(o[f - 1], l)); ed = cinza(e[n - 1]); h, w = sc.shape
    M, q = encaixe(ed, sc)
    if M is None: M = np.float32([[1, 0, -9999], [0, 1, 0]])   # sem encaixe: sai tudo vermelho, olhar
    v = cv2.warpAffine((ed < 140).astype(np.uint8), M, (w, h)); v = cv2.dilate(v, np.ones((9, 9), np.uint8))
    t = (sc < 128) & (v == 0)
    im = np.dstack([np.where(sc < 128, 120, 255).astype(np.uint8)] * 3); im[t] = (0, 0, 230)
    cv2.putText(im, f"p. {n}", (int(w * .4), 90), cv2.FONT_HERSHEY_SIMPLEX, 2, (200, 80, 0), 5)
    return cv2.copyMakeBorder(im, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(90, 90, 90))


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf")
    for k in range(0, len(QUAIS), 8):
        ims = [sumido(o, e, n) for n in QUAIS[k:k + 8]]; H = max(i.shape[0] for i in ims); W = max(i.shape[1] for i in ims)
        ims = [cv2.copyMakeBorder(i, 0, H - i.shape[0], 0, W - i.shape[1], cv2.BORDER_CONSTANT, value=(90, 90, 90)) for i in ims]
        ims += [np.full_like(ims[0], 255)] * (8 - len(ims))
        t = np.vstack([np.hstack(ims[:4]), np.hstack(ims[4:])]); cv2.imwrite(os.path.join(saida, f"mao-{k // 8 + 1}.png"), cv2.resize(t, None, fx=.55, fy=.55, interpolation=cv2.INTER_AREA))


if __name__ == "__main__":
    main(*sys.argv[1:3])
