"""Pares "original | PDF" de algumas páginas, lado a lado e pequenos, para conferir de olho se algo do livro ficou fora
(número da página, cabeçalho, linha), quando perdas.py dá alarme demais (continuação de 24/12: no "Análise de temas
sociais II" ele apontou 26 páginas com "linha perdida" que, abertas, estavam inteiras).

Uso: python pares.py <original.pdf> <editado.pdf> <mapa.json> <saida.png> <páginas do PDF: 4,21,23-30> [largura 260]
O mapa é o do m_mapa (página do PDF -> folha do original e metade). Só lê os PDFs.
"""
import json
import sys
import fitz
from PIL import Image, ImageDraw, ImageFont


def nums(t):
    out = []
    for p in t.split(","):
        if "-" in p:
            a, b = p.split("-"); out += range(int(a), int(b) + 1)
        elif p:
            out.append(int(p))
    return out


def render(pg, larg, clip=None):
    r = clip or pg.rect
    z = larg / r.width
    pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip, colorspace=fitz.csRGB)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def main():
    o, e, mp, saida, pags = sys.argv[1:6]
    larg = int(sys.argv[6]) if len(sys.argv) > 6 else 260
    mapa = {m[0]: (m[1], m[2]) for m in json.load(open(mp, encoding="utf-8"))}
    do, de = fitz.open(o), fitz.open(e)
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 15)
    cels = []
    for n in nums(pags):
        folha, metade = mapa[n]
        pg = do[folha - 1]
        r = pg.rect
        clip = {"esquerda": fitz.Rect(0, 0, r.width / 2, r.height), "direita": fitz.Rect(r.width / 2, 0, r.width, r.height)}.get(metade)
        a = render(pg, larg, clip)
        b = render(de[n - 1], larg)
        h = max(a.height, b.height)
        c = Image.new("RGB", (2 * larg + 16, h + 22), "#555")
        c.paste(a, (4, 20)); c.paste(b, (larg + 12, 20))
        ImageDraw.Draw(c).text((4, 2), f"PDF p. {n}  (folha {folha} {metade})  original | PDF", fill="yellow", font=fonte)
        cels.append(c)
    col = 3
    w = max(c.width for c in cels); h = max(c.height for c in cels)
    mos = Image.new("RGB", (col * w, ((len(cels) + col - 1) // col) * h), "white")
    for i, c in enumerate(cels):
        mos.paste(c, ((i % col) * w, (i // col) * h))
    mos.save(saida)
    print(saida, mos.size)


if __name__ == "__main__":
    main()
