"""As pecas de desenho dos prints dos revisores (faixas, molduras, cotas, livro aberto), no modelo do girar: faixa azul = original,
faixa laranja = editado, vermelho = o que olhar. Vieram do prints_noologia.py. So desenha; quem usa e o prints_<livro>.py.
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
AZUL, LARANJA, VERM, CINZA = (40, 90, 200), (230, 120, 20), (220, 20, 20), (120, 120, 120)


def fonte(t, neg=True):
    return ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf" if neg else r"C:\Windows\Fonts\segoeui.ttf", t)


def render(p, dpi, clip=None):
    x = p.get_pixmap(dpi=dpi, alpha=False, clip=clip)
    return Image.frombytes("RGB", (x.width, x.height), x.samples)


def moldura(im, cor=CINZA, b=2):
    e = Image.new("RGB", (im.width + 2 * b, im.height + 2 * b), cor); e.paste(im, (b, b)); return e


def lado(ims, rot, gap=24, t=20, base=False):
    f = fonte(t); W = sum(max(i.width, int(f.getlength(r)) + 8) for i, r in zip(ims, rot)) + gap * (len(ims) - 1)
    H = max(i.height for i in ims) + t + 14
    c = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(c); x = 0
    for i, r in zip(ims, rot):
        d.text((x + 2, 2), r, fill=(0, 0, 0), font=f); c.paste(i, (x, t + 12)); x += max(i.width, int(f.getlength(r)) + 8) + gap
    return c


def faixa(tit, frase, cor, c, W):
    t = Image.new("RGB", (W, c.height + 110), "white"); d = ImageDraw.Draw(t)
    d.rectangle([0, 0, W, 84], fill=cor)
    d.text((16, 6), tit, fill="white", font=fonte(28)); d.text((16, 46), frase, fill="white", font=fonte(21, False))
    t.paste(c, ((W - c.width) // 2, 96)); return t


def folha(tit, sub, faixas, arq):
    """faixas = [(titulo, frase, cor, conteudo)]. A largura cresce ate caber a frase mais comprida."""
    W = max([c.width + 40 for *_, c in faixas] + [int(fonte(32).getlength(tit)) + 40, int(fonte(21, False).getlength(sub)) + 40]
            + [int(fonte(21, False).getlength(f)) + 40 for _, f, _, _ in faixas] + [int(fonte(28).getlength(a)) + 40 for a, *_ in faixas])
    fs = [faixa(a, b, k, c, W) for a, b, k, c in faixas]
    t = Image.new("RGB", (W, 104 + sum(f.height + 10 for f in fs)), (245, 245, 245)); d = ImageDraw.Draw(t)
    d.text((16, 10), tit, fill=(0, 0, 0), font=fonte(32)); d.text((16, 58), sub, fill=(60, 60, 60), font=fonte(21, False)); y = 104
    for f in fs: t.paste(f, (0, y)); y += f.height + 10
    t.save(arq)


def elipse(im, mm, dpi, larg=5):
    k = dpi / 25.4; ImageDraw.Draw(im).ellipse([v * k for v in mm], outline=VERM, width=larg); return im


def caixa(im, mm, dpi, larg=4):
    """Quadro vermelho em volta, sem passar por cima da letra; mm medidos na propria pagina."""
    k = dpi / 25.4; ImageDraw.Draw(im).rectangle([int(v * k) for v in mm], outline=VERM, width=larg); return im


O = "ORIGINAL (o scan)"; E = "EDITADO (como sai no PDF)"


class Livro:
    def __init__(s, pasta): s.o = fitz.open(f"{pasta}/o.pdf"); s.e = fitz.open(f"{pasta}/e.pdf")
    def orig(s, n, dpi):
        f, l = onde(n); p = s.o[f - 1]; return render(p, dpi, metade(p, l))
    def ed(s, n, dpi): return render(s.e[n - 1], dpi)


def par(L, n, dpi):
    a, b = L.ed(n, dpi), L.ed(n + 1, dpi); t = Image.new("RGB", (a.width + b.width + 8, a.height), CINZA)
    t.paste(a, (0, 0)); t.paste(b, (a.width + 8, 0)); return t


def par_dif(L, n, dpi):
    """O livro aberto (par a esquerda, impar a direita) mesmo quando uma pagina e menor: as duas presas na dobra, pelo alto."""
    a, b = moldura(L.ed(n, dpi)), moldura(L.ed(n + 1, dpi)); t = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), "white")
    t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0)); return t


def aberto(L, n, dpi): return moldura(render(L.o[onde(n)[0] - 1], dpi))


def cota(d, x, y0, y1, texto, f):
    """Seta em pe de y0 a y1, com a medida ao lado."""
    d.line([(x, y0), (x, y1)], fill=VERM, width=4)
    for y in (y0, y1): d.line([(x - 9, y), (x + 9, y)], fill=VERM, width=4)
    d.text((x + 14, (y0 + y1) // 2 - 16), texto, fill=VERM, font=f, stroke_width=4, stroke_fill="white")


def corte(im, mm, dpi):
    """Pedaco da imagem, em mm (x0, y0, x1, y1)."""
    k = dpi / 25.4; return im.crop(tuple(int(v * k) for v in mm))
