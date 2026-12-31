"""As cortadas a mao por quem editou (as 31 da lista QUAIS): a metade do scan com a tinta que NAO chegou ao PDF pintada de vermelho (o resto em
cinza), para ver se o corte tirou letra, cabecalho ou numero. So le os PDFs; grava as folhas em <saida>.
Usa o encaixe do o_que_sumiu.py, sem esconder nenhuma faixa.
Uso: python cortadas_a_mao.py <pasta com o.pdf e e.pdf> <saida>
"""
import os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import cinza, encaixe
QUAIS = [3, 50, 66, 70, 90, 97, 98, 102, 108, 112, 116, 134, 136, 140, 146, 148, 152, 154, 164, 168, 170, 200, 202, 204, 206, 212, 214,
         222, 224, 230, 232]


def sumido(o, e, n):
    f, l = onde(n); sc = cinza(o[f - 1], metade(o[f - 1], l)); ed = cinza(e[n - 1]); h, w = sc.shape
    M, q = encaixe(ed, sc)
    v = cv2.warpAffine((ed < 140).astype(np.uint8), M, (w, h)); v = cv2.dilate(v, np.ones((9, 9), np.uint8))
    t = (sc < 128) & (v == 0)
    im = np.dstack([np.where(sc < 128, 120, 255).astype(np.uint8)] * 3); im[t] = (0, 0, 230)
    return cv2.copyMakeBorder(im, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(90, 90, 90))


def com_numero(im, n):
    """O numero da pagina numa faixa branca em cima da imagem, sem cobrir nada impresso."""
    im = cv2.copyMakeBorder(im, 100, 0, 0, 0, cv2.BORDER_CONSTANT, value=(255, 255, 255))
    cv2.putText(im, f"p. {n}", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 2, (200, 80, 0), 5); return im


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf")
    for k in range(0, len(QUAIS), 8):
        ims = [com_numero(sumido(o, e, n), n) for n in QUAIS[k:k + 8]]; H = max(i.shape[0] for i in ims); W = max(i.shape[1] for i in ims)
        ims = [cv2.copyMakeBorder(i, 0, H - i.shape[0], 0, W - i.shape[1], cv2.BORDER_CONSTANT, value=(90, 90, 90)) for i in ims]
        ims += [np.full_like(ims[0], 90)] * (8 - len(ims)); t = np.vstack([np.hstack(ims[:4]), np.hstack(ims[4:])]); cv2.imwrite(os.path.join(saida, f"mao-{k // 8 + 1}.png"), cv2.resize(t, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))


if __name__ == "__main__":
    main(*sys.argv[1:3])
