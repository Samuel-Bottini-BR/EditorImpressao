"""A foto com o que nao chegou ao PDF pintado de vermelho (o que chegou fica preto; o papel fica claro). A sombra da lombada e a beirada escura
tambem saem vermelhas, e isso e' o certo: o que importa e' nao haver LETRA vermelha. Seis paginas por imagem.
Uso: tinta_fora.py <saida> <p1,p2,...>"""
import sys
from nucleo import *


def pinta(n, rotulo=True):
    M, q = encaixe(n); a, c = foto(n)
    if M is None: return None
    e = cv2.warpAffine(editada(n), M, (a.shape[1], a.shape[0]), flags=cv2.INTER_AREA, borderValue=255)
    t = tinta(a, .75); tem = cv2.dilate((e < 170).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    o = cv2.cvtColor(np.clip(a.astype(int) // 3 + 165, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR); o[t & tem] = (0, 0, 0); o[t & ~tem] = (0, 0, 255)
    k = cv2.connectedComponentsWithStats((t & ~tem).astype(np.uint8)); s = k[2]
    for i in range(1, k[0]):                                    # ponto solto do papel (ate 0,06 mm2) nao distrai
        if s[i][4] < 12: y, x = s[i][1], s[i][0]; r = k[1][y:y + s[i][3], x:x + s[i][2]] == i; o[y:y + s[i][3], x:x + s[i][2]][r] = (205, 205, 205)
    if rotulo: cv2.putText(o, f"p. {n}", (40, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.8, (200, 60, 0), 4)
    return o


if __name__ == "__main__":
    ps = [int(x) for x in sys.argv[2].split(",")]
    for i in range(0, len(ps), 6):
        cs = [cv2.resize(pinta(n), (760, 1050), interpolation=cv2.INTER_AREA) for n in ps[i:i + 6]]
        while len(cs) % 3: cs.append(np.full_like(cs[0], 255))
        cv2.imwrite(f"{sys.argv[1]}/fora{i // 6 + 1:02d}.png", np.vstack([np.hstack(cs[j:j + 3]) for j in range(0, len(cs), 3)])); print(ps[i:i + 6])
