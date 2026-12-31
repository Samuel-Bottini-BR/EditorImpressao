"""A linha do Dividir esta na dobra? Para cada folha: acha no scan o fim do texto da pagina da esquerda e o comeco do texto da direita (pelo
encaixe do o_que_sumiu.py com a borda do texto medida pelo pinta_ao_lado.py) e procura a sombra da dobra SO entre os dois. Assim nao toma letra
por dobra, nem depende de a dobra estar no meio da folha (num livro anterior ela ia de 41% a 59%). Sombra com menos de 25 mm no total: "fraca".
Escreve: folha; paginas; linha e dobra em % da largura; a linha menos a dobra (mm); folga da linha ate o texto de cada lado (mm).
Uso: python dobra_entre_textos.py <rascunho com o.pdf, e.pdf, pinta.txt> [de] [ate]"""
import os, re, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import FOLHAS, LINHA, metade
from o_que_sumiu import MM, cinza, encaixe
S = sys.argv[1]; o, e = fitz.open(S + '/o.pdf'), fitz.open(S + '/e.pdf'); de, ate = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, 103)
T = {int(m[1]): (float(m[2]), float(m[3])) for m in (re.match(r'(\d+) texto ([\d.]+) a ([\d.]+)', l) for l in open(S + '/pinta.txt', encoding='utf-8')) if m}


def borda(n, l, f):
    if n not in T or n > len(e): return None
    pg = o[f - 1]; r = metade(pg, l); M, q = encaixe(cinza(e[n - 1]), cinza(pg, r))
    if M is None or q < 15: return None
    x = T[n][1] if l == 'esq' else T[n][0]
    v = [(M @ np.array([x / MM, y / MM, 1]))[0] * MM + r.x0 * 25.4 / 72 for y in (30, 180)]
    return max(v) if l == 'esq' else min(v)


for f in range(de, ate + 1):
    if f not in FOLHAS: continue
    # a folha 94 entra como se desse as p. 184 e 185 (a 184 veio da 95, a mesma folha fotografada outra vez)
    pg = o[f - 1]; W = pg.rect.width * 25.4 / 72; n = 2 * FOLHAS.index(f); a, b = borda(n, 'esq', f), borda(n + 1, 'dir', f); lin = LINHA[f - 1] * W
    if a is None and b is None: print(f'folha {f} (p. {n} e {n+1}): sem texto medido'); continue
    a2, b2 = (a if a is not None else b - 45) + 3, (b if b is not None else a + 45) - 3
    x = pg.get_pixmap(dpi=100, colorspace=fitz.csGRAY); k = 25.4 / 100; g = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128
    g = g[int(27 / k):]; i, j = int(a2 / k), int(b2 / k); c = sum(np.stack([g[:, i + t:j + t] for t in range(-3, 4)]).any(0)).astype(int) * k
    if c.size == 0: print(f"folha {f} (p. {n} e {n+1}): sem espaco entre os textos"); continue
    d, h = (i + int(np.median(np.flatnonzero(c >= c.max() - 1)))) * k, c.max()
    print(f'folha {f} (p. {n} e {n+1}): linha {lin/W*100:.1f}% dobra {d/W*100:.1f}% dif {lin-d:+.1f} mm | sombra {h:.0f} mm{" fraca" if h < 25 else ""} | folga esq {"-" if a is None else round(lin-a,1)} dir {"-" if b is None else round(b-lin,1)}')
