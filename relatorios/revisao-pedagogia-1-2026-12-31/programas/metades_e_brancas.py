"""As metades que nao foram para o PDF (folha 1 inteira, folha 2 esquerda, folha 130 direita) e as 5 paginas em branco (2, 26, 90, 102, 194), como
estao na foto: em cima a foto, embaixo a mesma com o contraste esticado (para ver letra fraca). Uso: metades_e_brancas.py <saida>"""
import sys
from nucleo import *
o = sys.argv[1]


def par(im, nome):
    im = cv2.resize(im, (560, int(im.shape[0] * 560 / im.shape[1])), interpolation=cv2.INTER_AREA); c = im.astype(np.float32); f = cv2.GaussianBlur(c, (0, 0), 25); x = np.clip(200 + (c - f) * 5, 0, 255).astype(np.uint8)
    t = np.full((34, 560), 255, np.uint8); cv2.putText(t, nome, (6, 25), cv2.FONT_HERSHEY_SIMPLEX, .75, 0, 2); return np.vstack([t, im[:780], np.full((8, 560), 0, np.uint8), x[:780]])


def met(f, l):
    p = doc("o")[f - 1]; r = p.rect; x = r.x0 + r.width * linha(f); return cinza(p, 130, fitz.Rect(r.x0, r.y0, x, r.y1) if l == "esq" else fitz.Rect(x, r.y0, r.x1, r.y1))


def junta(l): h = max(x.shape[0] for x in l); return np.hstack([np.vstack([x, np.full((h - x.shape[0], x.shape[1]), 255, np.uint8)]) for x in l])


cv2.imwrite(o + "/metades.png", junta([par(met(1, "esq"), "folha 1 esq"), par(met(1, "dir"), "folha 1 dir"), par(met(2, "esq"), "folha 2 esq"), par(met(130, "dir"), "folha 130 dir")]))
cv2.imwrite(o + "/brancas.png", junta([par(foto(n, 130)[0], f"p. {n} na foto") for n in (2, 26, 90, 102, 194)]))
for n in (2, 26, 90, 102, 194, 100):
    r = doc("e")[n - 1].rect; e = editada(n); print(n, f"{r.width / 72 * 25.4:.1f} x {r.height / 72 * 25.4:.1f} mm; pontos de tinta {int((e < 128).sum())}")
