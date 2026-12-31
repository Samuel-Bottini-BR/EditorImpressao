"""Separa o que veio do scan do que veio da linha do Dividir, no lugar do texto para o lado. Para cada pagina: a distancia, no scan, entre a
beirada de dentro do texto e a DOBRA (sombra), comparada com a mediana do livro (= quanto o proprio scan ja traz o texto fora do lugar), ao
lado do quanto o texto esta fora do lugar no papel do PDF. Diferenca entre os dois = efeito da linha fora da dobra.
A dobra e a coluna mais preta entre 47,5% e 53,5% da largura (no fim deste livro a dobra chega a 52,4%; com a faixa antiga, de 44% a 51,5%, o
programa tomava letra por dobra e acusou quatro folhas, das quais so uma tinha a linha fora); quando a sombra soma menos de 8 mm, a folha fica "sem dobra".
So le. Uso: python texto_e_dobra.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> [mm minimos = 4]
"""
import csv, json, os, sys
import cv2, fitz, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
from o_que_sumiu import MM, cinza, encaixe


def dobra(pg):
    """(posicao em mm, altura da sombra em mm)."""
    x = pg.get_pixmap(dpi=100, colorspace=fitz.csGRAY); k = 25.4 / 100
    g = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.stride)[:, :x.w] < 128
    a, b = int(x.w * .475), int(x.w * .535); c = sum(np.stack([g[:, a + j:b + j] for j in (-1, 0, 1)]).any(0)).astype(int)
    return (a + int(c.argmax())) * k, c.max() * k


def main(pasta, projeto, minimo=4.0):
    o, e = fitz.open(f"{pasta}/o.pdf"), fitz.open(f"{pasta}/e.pdf"); fs = json.load(open(projeto, encoding="utf-8"))["folhas"]
    lug = {int(q["p"]): q for q in csv.DictReader(open(f"{pasta}/lugar_papel.csv"))}; R = []
    for n in sorted(lug):
        f, l = onde(n); pg = o[f - 1]; r = metade(pg, l); sc = cinza(pg, r); ed = cinza(e[n - 1]); M, q = encaixe(ed, sc)
        if M is None or q < 15: continue
        # a beirada de FORA do texto e a que menos sofre com pinta solta: par usa a esquerda, impar a direita
        fora = float(lug[n]["esq"] if l == "esq" else lug[n]["dir"]); y = (float(lug[n]["alto"]) + float(lug[n]["pe"])) / 2
        x = (M @ np.array([fora / MM, y / MM, 1]))[0] * MM + r.x0 * 25.4 / 72
        d, alt = dobra(pg); R.append((n, f, x - d, fora, alt, fs[f - 1]["posicao_corte"] * pg.rect.width * 25.4 / 72 - d))
    med = {k: (np.median([v[2] for v in R if v[0] % 2 == k and v[4] > 100]), np.median([v[3] for v in R if v[0] % 2 == k])) for k in (0, 1)}
    for n, f, xd, fora, alt, lin in R:
        a, b = xd - med[n % 2][0], fora - med[n % 2][1]
        if abs(b) >= minimo or abs(lin) >= minimo:
            print(f"p. {n} (folha {f}): no PDF {b:+.1f} mm; no scan, contra a dobra, {a:+.1f} mm; linha {lin:+.1f} mm da dobra (sombra {alt:.0f} mm){' SEM DOBRA' if alt < 8 else ''}")


if __name__ == "__main__": main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 4.0)
