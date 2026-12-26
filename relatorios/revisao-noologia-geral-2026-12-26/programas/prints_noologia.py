"""Os prints dos erros do "Filosofia da crise", no modelo do girar: faixa azul = original, faixa laranja = editado,
o que olhar em vermelho. So le os PDFs; grava em <saida>. As pecas de desenho vem do prints_oratoria.py, do revisor da Oratoria.
Uso: python prints_crise.py <pasta com o.pdf e e.pdf> <saida>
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


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n); dpi = 50; k = dpi / 25.4
    # 1. paginas em branco menores: um par certo (110-111) e dois errados
    ns = (110, 136, 172); eds = []
    for n in ns:
        im = par_dif(L, n, dpi)
        if n != 110:
            w, h = L.ed(n, dpi).size; ImageDraw.Draw(im).rectangle([1, 1, w + 2, h + 2], outline=VERM, width=5)
        eds.append(im)
    folha("Erro 1 — páginas em branco menores que as outras", "São 16 das 26 páginas em branco. Cada desenho é o livro aberto em duas páginas.",
          [(O, "no papel, a página em branco tem o tamanho da página da frente", AZUL, lado([aberto(L, n, dpi) for n in ns], [f"folha {onde(n)[0]} do scan" for n in ns], 40)),
           (E, "a p. 110 saiu certa; a 136 e a 172 (vermelho) saíram 2 cm mais estreitas e 3,2 cm mais baixas", LARANJA,
            lado(eds, ["p. 110 e 111: certo", "p. 136 e 137: a 136 é menor", "p. 172 e 173: a 172 é menor"], 40))], A("erro-1-brancas-menores.png"))
    # 2. o texto mais para o pe: as beiradas do papel no scan = onde a sombra da dobra comeca e acaba
    n = 124; dpi = 62; k = dpi / 25.4; f = fonte(24)
    so = render(L.o[onde(n)[0] - 1], dpi); d = ImageDraw.Draw(so); y = lambda mm: int(mm * k)
    p = par(L, n, dpi); g = ImageDraw.Draw(p)
    import numpy as np
    def bloco(im, x0, x1):
        m = (np.asarray(im.convert("L"))[:, int(x0):int(x1)] < 110).mean(1); w = np.where(m > .06)[0]; return int(w[0]), int(w[-1])
    a0, a1 = bloco(so, so.width * .15, so.width * .35); b0, b1 = bloco(p, p.width * .15, p.width * .35)
    # as linhas so depois de medir: antes, o vermelho contava como texto e a medida dava 0,0 cm
    d.line([(0, y(18.3)), (so.width, y(18.3))], fill=VERM, width=2); d.line([(0, y(215.9 - 2.3)), (so.width, y(215.9 - 2.3))], fill=VERM, width=2)
    cm = lambda v: f"{v / k / 10:.1f} cm".replace(".", ",")
    x = int(so.width * .25); cota(d, x, y(18.3), a0, cm(a0 - y(18.3)), f); cota(d, x, a1, y(213.6), cm(y(213.6) - a1), f)
    x = int(p.width * .25); cota(g, x, 0, b0, cm(b0), f); cota(g, x, b1, p.height, cm(p.height - b1), f)
    folha("Observação — o texto fica mais para o pé da página", "Páginas 124 e 125 (no livro, 128 e 129). É assim no livro inteiro.",
          [(O, "as linhas vermelhas são o alto e o pé do papel do livro; acima dele há uma faixa branca da máquina de xerox", AZUL, moldura(so)),
           (E, "o branco de cima ficou bem maior que o do pé", LARANJA, moldura(p))], A("observacao-texto-para-o-pe.png"))
    # do scan: letras falhadas
    dpi = 150; q = lambda im: im.crop((int(im.width * .08), int(im.height * .60), int(im.width * .62), int(im.height * .80)))
    qe = lambda im: im.crop((int(im.width * .145), int(im.height * .60), int(im.width * .68), int(im.height * .80)))
    folha("Do scan — o começo das linhas falhado", "Página 104 (no livro, 108), um pedaço de perto. É das piores do livro.",
          [(O, "o xerox já perdeu parte das primeiras letras de cada linha", AZUL, moldura(q(L.orig(104, dpi)))),
           (E, "saiu igual; a edição não estragou nem consertou", LARANJA, moldura(qe(L.ed(104, dpi))))], A("do-scan-letras-falhadas-p104.png"))
    dpi = 60
    folha("Do scan — riscos pretos nas duas primeiras páginas", "Folha de rosto (p. 1) e página das edições (p. 2).",
          [(O, "os riscos já estão no xerox", AZUL, lado([moldura(L.orig(n, dpi)) for n in (1, 2)], ["p. 1", "p. 2"], 40)),
           (E, "ficaram iguais", LARANJA, lado([moldura(L.ed(n, dpi)) for n in (1, 2)], ["p. 1", "p. 2"], 40))], A("do-scan-riscos-p1-p2.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
