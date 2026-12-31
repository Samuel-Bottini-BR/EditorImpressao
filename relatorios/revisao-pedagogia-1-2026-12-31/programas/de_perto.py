"""O pior pedaco de cada pagina em preto e branco, de perto: foto em cima, PDF embaixo. As paginas vem na ordem da medida de letra.json (as que mais
perderam letra primeiro), fora as em cinza e as fotografias. Folhas de 8 pedacos. Uso: de_perto.py <saida> <quantas> [pular]"""
import sys, json
from nucleo import *
from letra_perdida import mapa
CINZA = {5, 6, 13, 15, 17, 29, 31, 33, 45, 87, 146, 158, 160, 162, 172, 174, 176, 178, 192, 196, 198, 204, 206, 208, 210, 212, 224, 226, 238, 242}
FOTOS = {61, 79, 80, 129, 130, 147, 148}


def pedaco(n, W=600, H=150, x=None, y=None):
    a, e, r, M = mapa(n)
    if x is None: y, x = np.unravel_index(np.argmax(r), r.shape)
    x0 = int(np.clip(x - W // 2, 0, a.shape[1] - W)); y0 = int(np.clip(y - H // 2, 0, a.shape[0] - H))
    f = a[y0:y0 + H, x0:x0 + W].astype(np.float32); f = np.clip((f - f.min()) / max(np.percentile(f, 95) - f.min(), 1) * 245, 0, 255).astype(np.uint8)
    return np.vstack([f, np.full((4, W), 90, np.uint8), e[y0:y0 + H, x0:x0 + W]])


if __name__ == "__main__":
    R = json.load(open(f"{S}/letra.json")); o = [int(n) for n, v in sorted(R.items(), key=lambda t: -t[1][0]) if int(n) not in CINZA | FOTOS]
    p = int(sys.argv[3]) if len(sys.argv) > 3 else 0; o = o[p:p + int(sys.argv[2])]
    for i in range(0, len(o), 8):
        cs = []
        for n in o[i:i + 8]:
            c = pedaco(n); t = np.full((26, c.shape[1]), 200, np.uint8); cv2.putText(t, f"p. {n}  ({R[str(n)][0]})", (6, 20), cv2.FONT_HERSHEY_SIMPLEX, .7, 0, 2); cs.append(np.vstack([t, c]))
        while len(cs) % 2: cs.append(np.full_like(cs[0], 255))
        im = np.vstack([np.hstack([cs[j], np.full((cs[j].shape[0], 8), 0, np.uint8), cs[j + 1]]) for j in range(0, len(cs), 2)])
        cv2.imwrite(f"{sys.argv[1]}/perto{(p + i) // 8 + 1:02d}.png", cv2.resize(im, None, fx=1.3, fy=1.3, interpolation=cv2.INTER_CUBIC)); print(o[i:i + 8])
