"""Folhas inteiras do original com a linha onde o programa dividiu (vermelho). Uso: folhas_com_a_linha.py <pasta> <projeto.json> <saida.png> folha folha..."""
import sys, json, fitz, numpy as np, cv2
S, J, saida, fs = sys.argv[1], sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4:]]
o = fitz.open(S+'/o.pdf'); fo = json.load(open(J, encoding='utf-8'))['folhas']
qs = []
for f in fs:
    p = o[f-1].get_pixmap(dpi=62, colorspace=fitz.csRGB)
    im = np.frombuffer(p.samples, np.uint8).reshape(p.h, p.w, 3).copy()[:, :, ::-1].copy()
    x = int(fo[f-1]['posicao_corte']*p.w)
    cv2.line(im, (x, 0), (x, p.h), (0, 0, 255), 2)
    cv2.putText(im, f'folha {f}  linha {fo[f-1]["posicao_corte"]:.3f}', (8, 16), 0, .5, (200, 0, 0), 1)
    im = cv2.resize(im, (730, 540)); qs.append(cv2.copyMakeBorder(im, 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=(120, 120, 120)))
while len(qs) % 2: qs.append(np.full_like(qs[0], 120))
cv2.imencode('.png', np.vstack([np.hstack(qs[i:i+2]) for i in range(0, len(qs), 2)]))[1].tofile(saida)
