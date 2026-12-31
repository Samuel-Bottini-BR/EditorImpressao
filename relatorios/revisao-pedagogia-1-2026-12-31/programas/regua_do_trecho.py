"""Para montar os prints: a beirada da dobra de uma pagina, foto (esquerda) e PDF (direita) no MESMO lugar, com a regua em mm da pagina do PDF ao
lado, para anotar em que altura fica cada linha ruim. Duas paginas por imagem. Uso: regua_do_trecho.py <saida> <p1,p2,...>"""
import sys
from nucleo import *


def casada(n, dpi=300):
    """(foto levada ao lugar da pagina do PDF, pagina do PDF), as duas em cinza e do mesmo tamanho."""
    M, _ = encaixe(n); e = editada(n, dpi); a, _ = foto(n, dpi); A = M.copy(); A[:, 2] *= dpi / DPI
    return cv2.warpAffine(a, A, (e.shape[1], e.shape[0]), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=255), e


if __name__ == "__main__":
    ps = [int(x) for x in sys.argv[2].split(",")]; K = 203.2 / 25.4
    for i in range(0, len(ps), 2):
        cs = []
        for n in ps[i:i + 2]:
            a, e = casada(n, 203); w = e.shape[1]; x0 = int(w - 62 * K) if n % 2 == 0 else int(14 * K); x1 = x0 + int(48 * K)
            r = np.full((e.shape[0], 60), 255, np.uint8)
            for mm in range(0, int(e.shape[0] / K), 5): cv2.putText(r, str(mm), (2, int(mm * K) + 5), cv2.FONT_HERSHEY_SIMPLEX, .5, 0, 1); cv2.line(r, (44, int(mm * K)), (60, int(mm * K)), 0, 1)
            c = np.hstack([r, a[:, x0:x1], np.zeros((e.shape[0], 4), np.uint8), e[:, x0:x1]]); cv2.putText(c, f"p. {n}", (70, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, 0, 3); cs.append(c[:, :])
        h = min(c.shape[0] for c in cs); cv2.imwrite(f"{sys.argv[1]}/regua{ps[i]:03d}.png", np.hstack([c[:h] for c in cs])); print(ps[i:i + 2])
