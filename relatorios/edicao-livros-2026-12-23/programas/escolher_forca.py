# Mede, página por página, qual "Força do preto" deixa a letra mais parecida com a do scan. Lê o que o pedidos/q_desenhar_forcas.py
# gravou (forcas/<nome>/pNNN-orig.png e pNNN-fNN.png). Em cada quadro de ~10 mm com letra, compara o preto e branco amaciado (como o
# scan borra) com o scan de luz igualada; nota 1.0 = mesmo desenho. A nota da página é a média dos 10% piores quadros (a letra que
# quebra no canto escuro, a que vira borrão na mancha). Só mede: quem escolhe olha as imagens. Uso: escolher_forca.py <nome> [pág,pág]
import re, sys
from pathlib import Path
import cv2
import numpy as np
RASC = Path("saida_edicao3b/forcas")

def notas(orig, pb, q=120):
    """Nota de cada quadro q x q com letra (correlação do preto e branco amaciado com o scan de luz igualada)."""
    o = orig.astype(np.float32)
    papel = cv2.GaussianBlur(cv2.dilate(o, np.ones((25, 25))), (0, 0), 20)
    o = cv2.GaussianBlur(np.clip(1 - o / np.maximum(papel, 1), 0, 1), (0, 0), 1.2)
    b = cv2.GaussianBlur((pb < 128).astype(np.float32), (0, 0), 3.0)
    s = {}
    for y in range(0, o.shape[0] - q + 1, q // 2):
        for x in range(0, o.shape[1] - q + 1, q // 2):
            A, B = o[y:y+q, x:x+q], b[y:y+q, x:x+q]
            if not .04 < B.mean() < .6:
                continue
            a, c = A - A.mean(), B - B.mean()
            s[(y, x)] = float((a * c).sum() / max(1e-6, np.sqrt((a * a).sum() * (c * c).sum())))
    return s

def pagina(nome, n):
    pasta = RASC / nome
    orig = cv2.imread(str(pasta / f"p{n:03d}-orig.png"), 0)
    todas = {}
    for arq in sorted(pasta.glob(f"p{n:03d}-f*.png")):
        pb = cv2.imread(str(arq), 0)
        if pb.shape != orig.shape:
            pb = cv2.resize(pb, orig.shape[::-1])
        todas[int(re.search(r"-f(\d+)", arq.name)[1])] = notas(orig, pb)
    comuns = set.intersection(*(set(v) for v in todas.values())) if todas else set()
    r = {}
    for f, v in todas.items():
        z = np.sort([v[k] for k in comuns])
        r[f] = (float(z[:max(1, len(z) // 10)].mean()), float(z.mean())) if len(z) else (0, 0)
    return r

if __name__ == "__main__":
    nome = sys.argv[1]
    pags = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else sorted({int(p.name[1:4]) for p in (RASC / nome).glob("p*-orig.png")})
    for n in pags:
        r = pagina(nome, n)
        m = max(r, key=lambda f: r[f][0]); g = max(r, key=lambda f: r[f][1])
        print(n, "piores:", m, "média:", g, " ".join(f"{f}={a:.3f}/{b:.3f}" for f, (a, b) in r.items()))
