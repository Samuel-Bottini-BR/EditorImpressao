"""Quanto cada pagina do PDF ainda esta torta (graus), pelas linhas do texto (o angulo em que as linhas ficam mais separadas). Nas fotografias, mede tambem
as beiradas de cima e de baixo da figura. Uso: reto.py"""
from nucleo import *


def torto(e, lim=3.0):
    """Pelos pontos de tinta, com um tremor de meio ponto: girar a imagem borra e fazia o zero ganhar sempre (deu 0,0 nas 256 na primeira vez)."""
    y, x = np.nonzero(e < 128); g = np.random.default_rng(0); q = g.choice(len(y), min(len(y), 60000), replace=False)
    y = y[q] + g.random(len(q)); x = x[q] + g.random(len(q)); h = e.shape[0] + 400
    def nota(a):
        c = np.histogram(y - (x - x.mean()) * np.tan(np.radians(a)), bins=h // 2, range=(-200, h - 200))[0].astype(float); return np.sum(c ** 2)
    A = np.arange(-lim, lim + .01, .2); a0 = A[int(np.argmax([nota(a) for a in A]))]; B = np.arange(a0 - .2, a0 + .21, .05)
    return float(B[int(np.argmax([nota(a) for a in B]))])


if __name__ == "__main__":
    F = (61, 62, 79, 80, 129, 130, 147, 148); R = {}
    for n in range(1, 257):
        if n in (2, 26, 90, 102, 194) or n in F: continue
        R[n] = round(torto(editada(n)), 2)
    v = np.array(list(R.values())); print("texto: maior", np.abs(v).max(), "mediana", np.median(np.abs(v)), "| 0,5 grau ou mais:", {n: x for n, x in R.items() if abs(x) >= .5})
    for n in F:
        e = editada(n); m = cv2.morphologyEx((e < 200).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((61, 61), np.uint8))
        k = cv2.connectedComponentsWithStats(m)
        for x, y, w, h, a in k[2][1:]:
            if a < 40000: continue
            r = (k[1] == [i for i in range(1, k[0]) if tuple(k[2][i]) == (x, y, w, h, a)][0])
            xs = np.arange(x + w // 10, x + w - w // 10, 5); top = [np.argmax(r[:, c]) for c in xs]; bot = [e.shape[0] - np.argmax(r[::-1, c]) for c in xs]
            g = lambda ys: round(float(np.degrees(np.arctan(np.polyfit(xs, ys, 1)[0]))), 2)
            print(n, f"figura {w / MM:.0f} x {h / MM:.0f} mm: beirada de cima {g(top)} graus, de baixo {g(bot)}")
        b = e.copy(); ys = np.where(m.any(1))[0]; b[:ys.max() + 8] = 255 if n not in (80, 130) else b[:ys.max() + 8]; print(n, "legenda (ultima):", round(torto(b), 2))
