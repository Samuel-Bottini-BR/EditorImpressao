"""O texto para o lado vem do scan ou do programa? Mede, na altura do meio da pagina, a distancia do texto ate a dobra no scan, e compara
com a distancia do texto ate a beirada de dentro no PDF, as duas contra a mediana das paginas do mesmo lado. A dobra e a sombra preta, procurada
so entre o fim do texto da esquerda e o comeco do texto da direita (assim a letra nunca e tomada por sombra). So le.
Uso: python scan_ou_programa.py <pasta> <projeto.json>"""
import json, os, sys
import fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import onde
K = 100 / 25.4
S, J = sys.argv[1], sys.argv[2]
o, e = fitz.open(S+'/o.pdf'), fitz.open(S+'/e.pdf'); fs = json.load(open(J, encoding='utf-8'))['folhas']


def cinza(p):
    x = p.get_pixmap(dpi=100, colorspace=fitz.csGRAY); return np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128


def texto(m):
    """Primeira e ultima coluna de texto numa faixa: colunas com tinta em varias linhas, sem colunas quase todas pretas (sombra)."""
    c = m.sum(0); b = np.where((c >= 6) & (c < .6 * m.shape[0]))[0]
    if len(b) < 60: return None
    g = np.split(b, np.where(np.diff(b) > 3 * K)[0] + 1); g = max(g, key=len); return g[0], g[-1]


R = {}
for n in range(1, 248):
    f, lado = onde(n); a = cinza(o[f-1]); h, w = a.shape; fx = slice(int(h*.35), int(h*.65)); m = a[fx]
    meio = int(w*.48); t = texto(m[:, :meio-int(6*K)] if n % 2 == 0 else m[:, meio+int(6*K):])
    b = e[n-1]; c = cinza(b); H, W = c.shape; u = texto(c[int(H*.38):int(H*.65)])
    if t is None or u is None: continue
    z = a[:, int(w*.455):int(w*.525)]; z = z | np.roll(z, 1, 1) | np.roll(z, -1, 1)
    d = int(w*.455) + int(np.argmax(z.sum(0))); linha = fs[f-1]['posicao_corte'] * w
    if n % 2 == 0: R[n] = ((d - t[1]) / K, (W - u[1]) / K, (linha - d) / K, z.sum(0).max() / K)
    else: R[n] = ((t[0] + meio + int(6*K) - d) / K, u[0] / K, (linha - d) / K, z.sum(0).max() / K)
for par in (0, 1):
    q = {n: v for n, v in R.items() if n % 2 == par}; ms, mp = np.median([v[0] for v in q.values()]), np.median([v[1] for v in q.values()])
    print(('pares' if par == 0 else 'impares') + f': no scan {ms:.1f} mm da dobra; no PDF {mp:.1f} mm da beirada de dentro')
    for n, v in q.items():
        if abs(v[1]-mp) >= 3: print(f'p. {n}: PDF {v[1]:.1f} ({v[1]-mp:+.1f}); scan {v[0]:.1f} ({v[0]-ms:+.1f}); veio do programa {v[1]-mp-(v[0]-ms):+.1f}; linha {v[2]:+.1f} da dobra; sombra {v[3]:.0f} mm')
