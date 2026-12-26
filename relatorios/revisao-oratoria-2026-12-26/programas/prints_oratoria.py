"""Os prints dos erros do "Curso de oratoria e retorica", no modelo do girar: faixa azul = original, faixa laranja = editado,
o que olhar em vermelho. So le os PDFs; grava em <saida>. As pecas de desenho vem do prints_temas.py, do revisor de Temas sociais.
Uso: python prints_oratoria.py <pasta com o.pdf e e.pdf> <saida>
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


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n); dpi = 50
    # 1. folha repetida
    ns = (146, 147, 148, 149); ims = [L.ed(n, dpi) for n in ns]
    elipse(ims[1], (124, 20, 136, 212), dpi, 4)
    folha("Erro 1 — a mesma folha do livro duas vezes", "As páginas 150 e 151 do livro saem duas vezes: p. 146 e 147 do PDF, e de novo p. 148 e 149.",
          [(O, "a folha foi fotografada duas vezes (folhas 74 e 75); a primeira foto saiu borrada na beirada direita", AZUL,
            lado([moldura(L.orig(n, dpi)) for n in ns], ["folha 74", "folha 74", "folha 75", "folha 75"])),
           (E, "as quatro ficaram; a p. 147 é a estragada, com restos de letra na margem (vermelho); a p. 149 é a boa", LARANJA,
            lado([moldura(i) for i in ims], [f"p. {n} (no livro, {n+4 if n < 148 else n+2})" for n in ns]))], A("erro-1-folha-repetida.png"))
    # 2. barra deitada
    ns = (14, 15, 1, 11, 161); cx = {14: (3, 202, 147, 219), 15: (3, 205, 147, 221), 1: (3, 2, 147, 17), 11: (3, 2, 147, 17), 161: (3, 1, 147, 14)}
    folha("Erro 2 — barra preta deitada em cima ou no pé", "As cinco páginas em que ela é mais comprida: uns 13 cm, quase de lado a lado.",
          [(O, "é a borda preta da folha fotografada", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], [f"p. {n}" for n in ns])),
           (E, "um pedaço da borda ficou na página (círculo vermelho); não encosta no texto", LARANJA,
            lado([moldura(elipse(L.ed(n, dpi), cx[n], dpi, 4)) for n in ns], [f"p. {n}" for n in ns]))], A("erro-2-barra-deitada.png"))
    # 3. sombra da dobra
    ns = (11, 16, 160); cx = {11: (4, 22, 18, 220), 16: (133, 4, 147, 218), 160: (134, 40, 146, 220)}
    folha("Erro 3 — a sombra da dobra do livro na beirada", "São só estas três páginas no livro inteiro.",
          [(O, "a sombra preta está na dobra, de alto a baixo", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], [f"p. {n}" for n in ns], 40)),
           (E, "sobrou parte dela (vermelho); não encosta em nenhuma letra", LARANJA,
            lado([moldura(elipse(L.ed(n, dpi), cx[n], dpi, 4)) for n in ns], [f"p. {n}" for n in ns], 40))], A("erro-3-sombra-da-dobra.png"))
    # 4. pares
    import numpy as np
    def cab(im, x0, x1, de=12):   # primeira linha com tinta de texto na faixa do meio, sem os mm de cima
        m = (np.asarray(im.convert("L"))[:, int(x0):int(x1)] < 110).mean(1); m[:int(de * k)] = 0
        return int(np.where(m > .08)[0][0])
    dpi = 58; k = dpi / 25.4; ss, pp, rs, rp = [], [], [], []
    for n, como in ((20, "baixa"), (176, "alta")):
        f, _ = onde(n); so = render(L.o[f - 1], dpi); p = par(L, n, dpi); W = so.width; w = (p.width - 8) // 2
        yo, yd0 = cab(so, W * .16, W * .30, 22), cab(so, W * .68, W * .82, 22); ye, yd = cab(p, w * .4, w * .65), cab(p, w + 8 + w * .4, w + 8 + w * .65)
        print(n, "scan dif mm", round((yd0 - yo) / k, 1), "editado dif mm", round((yd - ye) / k, 1))
        for im, y in ((so, yo), (p, ye)): ImageDraw.Draw(im).line([(0, y - 4), (im.width, y - 4)], fill=VERM, width=2)
        ImageDraw.Draw(p).ellipse([w + 30, yd - 14, w * 2, yd + 19], outline=VERM, width=4)
        ss.append(moldura(so)); pp.append(moldura(p)); rs.append(f"folha {f} do scan"); rp.append(f"p. {n} e {n+1}: a da direita ficou uns 5 mm mais {como}")
    folha("Erro 4 — as duas páginas de frente em alturas diferentes", "Dois pares, como o livro aberto. A linha vermelha marca o alto da página da esquerda.",
          [(O, "as duas páginas começam quase na mesma altura", AZUL, lado(ss, rs, 50)),
           (E, "a da direita ficou em outra altura (círculo vermelho)", LARANJA, lado(pp, rp, 50))], A("erro-4-alturas.png"))
    # 5. p. 201
    dpi = 50; k = dpi / 25.4; ns = (199, 201, 203); meia = lambda im: im.crop((0, 0, im.width, im.height // 2)); mg = {199: 23, 201: 11.7, 203: 23}; ee = []
    for n in ns:
        im = L.ed(n, dpi); g = ImageDraw.Draw(im); y = 34; x = mg[n] * k
        g.line([(0, y), (x, y)], fill=VERM, width=4); g.line([(x - 2, y - 8), (x - 2, im.height)], fill=VERM, width=2)
        g.text((x + 8, y - 13), f"{mg[n]/10:.1f} cm".replace(".", ","), fill=VERM, font=fonte(18), stroke_width=4, stroke_fill="white"); ee.append(moldura(meia(im)))
    folha("Erro 5 — o texto da p. 201 perto demais da dobra", "Três páginas do lado direito do livro aberto: a dobra fica à esquerda delas. Só a metade de cima.",
          [(O, "nas três, o texto está quase à mesma distância da dobra", AZUL, lado([moldura(meia(L.orig(n, dpi))) for n in ns], [f"p. {n}" for n in ns], 40)),
           (E, "na p. 201 a margem da dobra é metade da das outras (medida em vermelho)", LARANJA, lado(ee, [f"p. {n}" for n in ns], 40))], A("erro-5-texto-na-dobra-p201.png"))
    # do scan: p. 217
    dpi = 80; q = lambda im: im.crop((0, int(im.height * .2), im.width, int(im.height * .66)))
    folha("Do scan — a p. 217 (no livro, 219) precisa de outra cópia", "O papel mexeu na hora da foto: as letras saíram dobradas.",
          [(O, "as palavras já estão borradas", AZUL, moldura(q(L.orig(217, dpi)))), (E, "saiu igual; a edição não estragou nem consertou", LARANJA, moldura(q(L.ed(217, dpi))))],
          A("do-scan-p217.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
