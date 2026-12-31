"""Acha os pontos que o PDF novo tem e o de hoje não tem, fora do texto.

Uso: pontos_novos.py <novo.pdf> <hoje.pdf> "<páginas>" [saida.png]   (páginas "*" = o livro todo)
Junta a tinta em blocos; o bloco solto (pequeno e a mais de 3 mm do bloco de
texto) é procurado no PDF de hoje depois de alinhar as duas páginas pelo texto.
Só lê os PDFs. Seguro mudar: SOLTO_MM e MINIMO. Arriscado: o alinhamento
(sem ele, tudo que andou 1 mm vira "novo").
"""
import sys
import cv2
import fitz
import numpy as np

DPI, SOLTO_MM, MINIMO = 200, 3.0, 6
MM = DPI / 25.4


def tinta(pdf, n):
    p = pdf[n - 1].get_pixmap(dpi=DPI, colorspace=fitz.csGRAY)
    return (np.frombuffer(p.samples, np.uint8).reshape(p.h, p.stride)[:, :p.w] < 150).astype(np.uint8)


def texto(t):
    """Máscara do texto: o que, engrossado 2 mm, forma bloco largo."""
    k = np.ones((int(2.5 * MM), int(2.5 * MM)), np.uint8)
    n, r, s, _ = cv2.connectedComponentsWithStats(cv2.dilate(t, k))
    m = np.zeros_like(t)
    for i in range(1, n):
        if s[i][2] > 12 * MM and s[i][3] < 0.95 * t.shape[0] and s[i][3] > 3 * MM:
            m[r == i] = 1
    return m


def principal():
    novo, hoje = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])
    fotos = []
    if sys.argv[3] == "*":
        paginas = [n for n in range(1, len(novo) + 1)]
    else:
        paginas = [int(x) for x in sys.argv[3].split(",")]
    for n in paginas:
        a, b = tinta(novo, n), tinta(hoje, n)
        if a.shape == b.shape and (a == b).all():
            continue
        if not a.any():
            continue
        L, A = max(a.shape[1], b.shape[1]) + 200, max(a.shape[0], b.shape[0]) + 200
        def tela(t):
            z = np.zeros((A, L), np.uint8); z[:t.shape[0], :t.shape[1]] = t; return z
        ta, tb = tela(a), tela(b)
        (dx, dy), _ = cv2.phaseCorrelate(ta.astype(np.float32), tb.astype(np.float32))
        dx, dy = int(round(dx)), int(round(dy))
        m = texto(a)
        k = np.ones((2 * int(SOLTO_MM * MM) + 1,) * 2, np.uint8)
        perto = cv2.dilate(m, k)
        q, r, s, _ = cv2.connectedComponentsWithStats(a)
        for i in range(1, q):
            x, y, w, h, area = s[i]
            if area < MINIMO or perto[y:y + h, x:x + w].any():
                continue
            y0, x0 = max(0, y + dy - 6), max(0, x + dx - 6)
            tem = tb[y0:y + dy + h + 6, x0:x + dx + w + 6].sum()
            if tem <= area * .4:
                print(f"p. {n}: ponto NOVO a {x/MM:.1f} x {y/MM:.1f} mm, {w/MM:.1f} x {h/MM:.1f} mm")
            if tem <= area * .4:
                g = 60
                c = np.pad((1 - a) * 255, g, constant_values=170)[y:y + h + 2 * g, x:x + w + 2 * g]
                c = cv2.resize(c, (300, 300), interpolation=cv2.INTER_NEAREST)
                cv2.putText(c, f"p{n}", (5, 25), 0, .8, 90, 2); fotos.append(c)
    if len(sys.argv) > 4 and fotos:
        while len(fotos) % 5: fotos.append(np.full((300, 300), 200, np.uint8))
        cv2.imwrite(sys.argv[4], np.vstack([np.hstack(fotos[i:i + 5]) for i in range(0, len(fotos), 5)]))


principal()
