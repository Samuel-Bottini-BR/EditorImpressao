"""Parte cada folha do impresso (duas paginas) em esquerda (e) e direita (d), na coluna da sombra da lombada
(a coluna mais preta do meio; sem sombra, o meio branco), e aumenta 2x para o leitor de texto do Windows.
Uso: dividir_folhas.py <pasta das folhas> <pasta das metades>"""
import sys, os, glob
import numpy as np
from PIL import Image
orig, dest = sys.argv[1:]
os.makedirs(dest, exist_ok=True)
for f in sorted(glob.glob(os.path.join(orig, "f[0-9]*.png"))):
    im = Image.open(f).convert("L"); a = np.asarray(im) < 128
    L = a.shape[1]; ini, fim = int(L*.42), int(L*.60)
    col = a[:, ini:fim].mean(0)
    # o vao entre as duas colunas de texto: o trecho comprido com pouca tinta, fora a sombra da lombada
    pico = int(col.argmax())
    if col.max() > .3:                      # cresce a partir do ponto mais preto, no maximo 60 pontos de cada lado
        x1 = pico
        while x1 > 0 and pico - x1 < 60 and col[x1] > .03: x1 -= 1
        x2 = pico
        while x2 < len(col)-1 and x2 - pico < 60 and col[x2] > .03: x2 += 1
        x1 += ini; x2 += ini
    else:                                   # sem sombra: o meio do maior vao branco
        vaos, k = [], 0
        while k < len(col):
            j = k
            while j < len(col) and col[j] < .02: j += 1
            if j > k: vaos.append((j-k, k, j))
            k = j + 1
        _, k, j = max(vaos)
        x1 = x2 = ini + (k+j)//2
    nome = os.path.basename(f)[:-4]
    for lado, cx in (("e", (0, x1)), ("d", (x2, L))):
        p = im.crop((cx[0], 0, cx[1], im.height)); p = p.resize((p.width*2, p.height*2), Image.LANCZOS)
        q = Image.new("L", (p.width+80, p.height+80), 255); q.paste(p, (40, 40)); q.save(os.path.join(dest, nome+lado+".png"))
    print(nome, x1, x2, round(float(col.max()), 2))
