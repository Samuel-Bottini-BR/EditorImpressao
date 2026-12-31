"""Acha, em cada pagina do PDF editado, o texto (coluna das linhas compridas) e a tinta solta que ficou longe dele, dos lados e no alto.
Serve para saber se foi uma pinta do scanner que tirou o texto do lugar: as margens iguais centram o que foi guardado, com a pinta junto.
Escreve: pagina; borda esquerda e direita do texto (mm); quanto o meio do texto esta fora do meio da pagina; pintas soltas a mais de 4 mm do texto
(lado, distancia do texto, tamanho); o meio de tudo o que tem tinta.   Uso: python pinta_ao_lado.py <pasta do rascunho> [paginas ou 'todas']"""
import sys, cv2, fitz, numpy as np
S = sys.argv[1]; doc = fitz.open(S + '/e.pdf'); D = 150; k = 25.4 / D
pgs = range(1, len(doc) + 1) if sys.argv[2] == 'todas' else [int(x) for x in sys.argv[2].split(',')]
for n in pgs:
    x = doc[n - 1].get_pixmap(dpi=D, alpha=False, colorspace=fitz.csGRAY); g = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w]
    b = (g < 140).astype(np.uint8)
    if b.sum() < 200: print(n, 'em branco'); continue
    m = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((3, 25), np.uint8)); q, _, st, _ = cv2.connectedComponentsWithStats(m)
    L = [s for s in st[1:] if s[2] * k > 60 and s[3] * k < 9]
    if len(L) < 3: print(n, 'poucas linhas'); continue
    e, d = np.percentile([s[0] for s in L], 20) * k, np.percentile([s[0] + s[2] for s in L], 80) * k; topo = min(s[1] for s in L) * k
    q2, _, s2, _ = cv2.connectedComponentsWithStats(b, connectivity=8); P = []
    for s in s2[1:]:
        if s[4] < 4: continue
        a, c = s[0] * k, (s[0] + s[2]) * k
        if a > d + 4: P.append(f'dir +{a - d:.1f} mm ({s[2]*k:.1f}x{s[3]*k:.1f}, y{s[1]*k:.0f})')
        elif c < e - 4: P.append(f'esq +{e - c:.1f} mm ({s[2]*k:.1f}x{s[3]*k:.1f}, y{s[1]*k:.0f})')
    xs = np.where(b.sum(0) > 0)[0]; W = x.w * k
    print(f'{n} texto {e:.1f} a {d:.1f} | texto fora do meio {((e + d) - W) / 2:+.1f} | tinta toda fora do meio {((xs[0] + xs[-1]) * k - W) / 2:+.1f} |', '; '.join(P[:5]))
