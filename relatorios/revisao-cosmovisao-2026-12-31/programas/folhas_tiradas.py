"""Cada folha tirada ao lado da que ficou (as duas inteiras, uma em cima da outra). Uso: folhas_tiradas.py <pasta> <tirada> <ficou> <saida.png>"""
import sys, fitz, numpy as np, cv2
S, a, b, saida = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
o = fitz.open(S+'/o.pdf'); L = []
for f, t in ((a, 'TIRADA'), (b, 'FICOU')):
    p = o[f-1].get_pixmap(dpi=100, colorspace=fitz.csGRAY)
    im = np.frombuffer(p.samples, np.uint8).reshape(p.h, p.stride)[:, :p.w].copy()
    t = np.full((26, p.w), 90, np.uint8); cv2.putText(t, f'folha {f} do original  ' + ('TIRADA' if f == a else 'FICOU'), (8, 19), 0, .6, 255, 2)
    L.append(np.vstack([t, im]))
w = max(x.shape[1] for x in L); L = [cv2.copyMakeBorder(x, 0, 0, 0, w-x.shape[1], cv2.BORDER_CONSTANT, value=90) for x in L]
cv2.imencode('.png', np.vstack(L))[1].tofile(saida)
