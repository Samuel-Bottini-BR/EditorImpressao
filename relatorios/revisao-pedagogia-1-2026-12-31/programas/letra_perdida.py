"""Quanto da letra da foto nao chegou ao PDF, por pedaco (janela de 20 x 6 mm). Feito para foto cinza: a letra da foto e' o escuro acima do papel em
volta, dividido pelo escuro do meio dos tracos dali (o borrao da lombada tambem conta); perdido = letra da foto onde o PDF ficou branco (com 1 ponto
de folga). Mostra as piores paginas; guarda tudo em letra.json. Uso: letra_perdida.py <de> <ate>"""
import sys, json
from nucleo import *


def mapa(n):
    M, q = encaixe(n)
    if M is None or q < 60: return None
    a, _ = foto(n); f = plana(a).astype(np.float32); esc = np.clip(255 - f - 25, 0, None)          # escuro acima do papel (25 = grao do papel)
    e = cv2.warpAffine(editada(n), M, (a.shape[1], a.shape[0]), flags=cv2.INTER_AREA, borderValue=255); e2 = cv2.erode(e, np.ones((3, 3), np.uint8))
    tp = (e < 128).astype(np.uint8)
    txt = cv2.morphologyEx(tp, cv2.MORPH_CLOSE, np.ones((9, 25), np.uint8)); w, h = 157, 47
    b = lambda x: cv2.boxFilter(x.astype(np.float32), -1, (w, h), normalize=True, borderType=cv2.BORDER_CONSTANT)
    per = esc * (e2 > 150) * txt; tot = esc * txt
    r = b(per) / np.maximum(b(tot), 1e-3); r[b(txt) < .30] = 0
    return a, e, r, M


if __name__ == "__main__":
    c = f"{S}/letra.json"; R = json.load(open(c)) if os.path.exists(c) else {}
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        m = mapa(n)
        if m is None: continue
        r = m[2]; y, x = np.unravel_index(np.argmax(r), r.shape); R[str(n)] = [round(float(r[y, x]), 3), int(x), int(y), round(float(np.mean(r[r > 0])), 3)]
    json.dump(R, open(c, "w")); print(len(R)); print(" ".join(f"{n}:{v[0]}/{v[3]}" for n, v in sorted(R.items(), key=lambda t: -t[1][0])))
