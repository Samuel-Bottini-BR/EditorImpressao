"""Onde o texto cai em cada pagina do PDF e onde estava na foto. Por pagina: altura da primeira linha e do numero de baixo (mm do alto da folha do
PDF), centro do texto (mm da esquerda) e, com o encaixe, os mesmos pontos na foto. Depois compara:
 (1) o numero de baixo de cada pagina com a mediana das outras; (2) as duas paginas da mesma folha: diferenca de altura no PDF menos a da foto (o que a
edicao fez, sem o que ja era do livro). Uso: lugar_do_texto.py"""
import json
from nucleo import *


def caixa(n):
    e = editada(n); t = (e < 128).astype(np.uint8); k = cv2.connectedComponentsWithStats(t)[2][1:]
    t2 = np.zeros_like(t)
    for x, y, w, h, a in k:
        if a >= 12 and h >= 6 or (w >= 14 and a >= 25): t2[y:y + h, x:x + w] |= t[y:y + h, x:x + w]
    t2 = cv2.morphologyEx(t2, cv2.MORPH_CLOSE, np.ones((3, 25), np.uint8)); k = cv2.connectedComponentsWithStats(t2)[2][1:]; k = [c for c in k if c[2] >= 30 and c[3] >= 8]
    if not k: return None
    a = np.array(k); return dict(x0=int(a[:, 0].min()), y0=int(a[:, 1].min()), x1=int((a[:, 0] + a[:, 2]).max()), y1=int((a[:, 1] + a[:, 3]).max()), W=e.shape[1], H=e.shape[0])


if __name__ == "__main__":
    R = {}
    for n in range(1, 257):
        c = caixa(n)
        if not c: continue
        M, q = encaixe(n); xm = (c["x0"] + c["x1"]) / 2
        r = dict(alto=c["y0"] / MM, pe=c["y1"] / MM, centro=xm / MM, larg=(c["x1"] - c["x0"]) / MM, W=c["W"] / MM)
        if M is not None:
            _, col = foto(n); a = M @ [xm, c["y0"], 1]; b = M @ [xm, c["y1"], 1]; r.update(falto=a[1] / MM, fpe=b[1] / MM, fcentro=abs((a[0] + b[0]) / 2 - col) / MM)
        R[n] = r
    json.dump(R, open(f"{S}/lugar.json", "w"))
    pe = np.median([r["pe"] for r in R.values()]); print("pe mediano", round(pe, 1), "| centro par", round(np.median([r["centro"] for n, r in R.items() if n % 2 == 0]), 1), "impar", round(np.median([r["centro"] for n, r in R.items() if n % 2]), 1))
    print("pe longe da mediana (mm):", [(n, round(r["pe"] - pe, 1)) for n, r in R.items() if abs(r["pe"] - pe) > 3])
    print("alto/pe por abertura:", [(n, round(R[n]["alto"], 1), round(R[n]["pe"], 1)) for n in (27, 91, 103, 157, 195, 221, 241)])
    print("\npares: folha com diferenca feita pela edicao >= 3 mm")
    for n in range(2, 256, 2):
        if n in R and n + 1 in R and "fpe" in R[n] and "fpe" in R[n + 1]:
            dp = R[n + 1]["pe"] - R[n]["pe"]; df = R[n + 1]["fpe"] - R[n]["fpe"]
            if abs(dp - df) >= 3 or abs(dp) >= 4: print(f"{n}/{n + 1}: no PDF {dp:+.1f}  na foto {df:+.1f}  edicao {dp - df:+.1f}")
    for l in (0, 1):
        m = np.median([r["centro"] for n, r in R.items() if n % 2 == l])
        print("centro fora >=4 mm", "par" if l == 0 else "impar", [(n, round(r["centro"] - m, 1), round(r["larg"])) for n, r in R.items() if n % 2 == l and abs(r["centro"] - m) >= 4])
