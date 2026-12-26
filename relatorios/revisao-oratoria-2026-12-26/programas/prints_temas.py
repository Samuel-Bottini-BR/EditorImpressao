"""Os prints dos erros da "Analise de temas sociais" II e III, no modelo do girar: faixa azul = original, faixa laranja =
editado, o que olhar em vermelho. So le os PDFs; grava em <saida>. As pecas de desenho vem do prints_sabedoria.py.
Uso: python prints_temas.py <pasta com o2/e2/o3/e3.pdf> <saida>
"""
import os, sys
import fitz
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import metade, onde
AZUL, LARANJA, VERM, CINZA = (40, 90, 200), (230, 120, 20), (220, 20, 20), (120, 120, 120)
R = {"2": "II", "3": "III"}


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


class Livro:
    def __init__(s, pasta): s.o = {v: fitz.open(f"{pasta}/o{v}.pdf") for v in "23"}; s.e = {v: fitz.open(f"{pasta}/e{v}.pdf") for v in "23"}
    def orig(s, v, n, dpi):
        f, l = onde(n); p = s.o[v][f - 1]; return render(p, dpi, metade(p, l))
    def ed(s, v, n, dpi): return render(s.e[v][n - 1], dpi)
    def mm(s, v, n): r = s.e[v][n - 1].rect; return r.width / 72 * 25.4, r.height / 72 * 25.4


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    # 1. risco deitado no pe das aberturas
    dpi = 50; oo, ee, rr = [], [], []
    for v, n in (("2", 163), ("2", 181), ("3", 159), ("3", 95)):
        w, h = L.mm(v, n); baixo = lambda im: im.crop((0, int(im.height * .62), im.width, im.height))   # so o pe da pagina
        oo.append(moldura(baixo(L.orig(v, n, dpi))))
        ee.append(moldura(baixo(elipse(L.ed(v, n, dpi), (6, h - 16, w - 6, h - 1), dpi)))); rr.append(f"vol. {R[v]}, p. {n}")
    folha("Erro 1 — faixa preta deitada no pé da página", "O terço de baixo de quatro páginas que abrem capítulo. A faixa tem uns 12 cm de comprimento e 1 a 2 mm de altura.",
          [("ORIGINAL (o scan)", "a borda preta da folha fotografada está embaixo", AZUL, lado(oo, rr)),
           ("EDITADO (como sai no PDF)", "sobrou um pedaço dela, centrado, embaixo do texto (círculo vermelho)", LARANJA, lado(ee, rr))], A("erro-1-faixa-deitada-no-pe.png"))
    # 2. a sombra da lombada
    oo, ee, rr = [], [], []
    for v, n in (("2", 62), ("2", 126), ("3", 168), ("3", 13)):
        oo.append(moldura(L.orig(v, n, dpi))); im = L.ed(v, n, dpi); w, h = L.mm(v, n)
        x0, x1 = {62: (138, 152), 126: (17, 40), 168: (129, 144), 13: (9, 24)}[n]; caixa = (x0, 3, x1, h - 8)
        ee.append(moldura(elipse(im, caixa, dpi, 4))); rr.append(f"vol. {R[v]}, p. {n}")
    folha("Erro 2 — a sombra da lombada, os casos mais fortes", "A faixa preta que o scan tem na dobra do livro ficou na página, de alto a baixo.",
          [("ORIGINAL (o scan)", "a sombra preta está na dobra; na p. 126 a folha foi fotografada dobrada", AZUL, lado(oo, rr)),
           ("EDITADO (como sai no PDF)", "sobrou a faixa quase inteira (vermelho); não cobre letra que o scan já não cobrisse", LARANJA, lado(ee, rr))], A("erro-2-sombra-da-lombada.png"))
    # 2b. fora da lista
    ims, rot = [], []
    for v, n in (("2", 28), ("2", 32), ("2", 94), ("2", 156), ("2", 186), ("3", 69), ("3", 72), ("3", 174), ("3", 186)):
        p = L.e[v][n - 1]; r = p.rect; q = 40 / 25.4 * 72
        c = fitz.Rect(r.x0, r.y0, r.x0 + q, r.y1) if n % 2 else fitz.Rect(r.x1 - q, r.y0, r.x1, r.y1)
        ims.append(moldura(render(p, 70, c))); rot.append(f"{R[v]} p.{n}")
    folha("Erro 2 — páginas com o risco que não estão na lista de quem editou", "Tira de 4 cm da beirada de dentro, ampliada. São 21 páginas no volume II e 18 no III.",
          [("EDITADO (como sai no PDF)", "o risco preto da sombra está lá e não encosta na letra", LARANJA, lado(ims, rot, 14, 18))], A("erro-2-risco-fora-da-lista.png"))
    # 3. tamanho
    linhas = []
    for v, n in (("2", 22), ("2", 59), ("2", 120), ("3", 6), ("3", 14)):
        ims, rot = [], []
        for k in (n - 1, n, n + 1):
            w, h = L.mm(v, k); ims.append(moldura(L.ed(v, k, 30), VERM if k == n else CINZA, 4 if k == n else 2))
            rot.append(f"vol. {R[v]}, p. {k}: " + f"{w/10:.1f} x {h/10:.1f}".replace(".", ","))
        linhas.append(lado(ims, rot, 40, 15))
    col = max(l.width for l in linhas) + 50; alt = max(l.height for l in linhas) + 16
    a = Image.new("RGB", (col * 3 - 40, alt * 2), "white")
    for k, l in enumerate(linhas): a.paste(l, (k % 3 * col, k // 3 * alt))
    folha("Erro 3 — páginas de outro tamanho", "Volume II: p. 22, 59 e 120 (as outras têm 15,8 x 23,3 cm). Volume III: p. 6 e 14 (as outras, 15,8 x 22,9 cm).",
          [("EDITADO (como sai no PDF, na mesma escala)", "a página de moldura vermelha não tem o tamanho das vizinhas; a p. 59 ainda tem a borda preta do scan em volta", LARANJA, a)], A("erro-3-outro-tamanho.png"))
    # 3b. p. 59 de perto
    o, e = moldura(L.orig("2", 59, 62)), moldura(L.ed("2", 59, 62))
    folha("Erro 3 — volume II, p. 59 (no livro, 63)", "A única página de texto que saiu de outro tamanho.",
          [("ORIGINAL (o scan)", "a borda preta da foto está em volta da página", AZUL, o),
           ("EDITADO (como sai no PDF)", "a borda preta ficou à esquerda, à direita e embaixo; o texto está inteiro", LARANJA, e)], A("erro-3-pagina-59.png"))
    # 4. pares
    for v, n, alt, como in (("2", 152, 6, "alta"), ("3", 160, 6, "baixa")):
        dpi = 62; f, _ = onde(n); so = render(L.o[v][f - 1], dpi)
        ie, idd = L.ed(v, n, dpi), L.ed(v, n + 1, dpi); par = Image.new("RGB", (ie.width + idd.width + 8, ie.height), CINZA)
        par.paste(ie, (0, 0)); par.paste(idd, (ie.width + 8, 0))
        import numpy as np
        def cab(im, x0, x1):
            a = np.asarray(im.convert("L"))[:, int(x0):int(x1)] < 110; m = a.mean(1); m[:int(dpi / 25.4 * 10)] = 0
            return int(np.where(m > .08)[0][0])
        W, H = so.size
        yo = cab(so, W * .14, W * .33); ye = cab(par, ie.width * .32, ie.width * .68); yd = cab(par, ie.width + 8 + ie.width * .32, ie.width + 8 + ie.width * .68)
        print(v, n, "scan esq", yo, "dir", cab(so, W * .67, W * .86), "edit", ye, yd, "dif mm", (yd - ye) / dpi * 25.4)
        ImageDraw.Draw(so).line([(0, yo - 5), (W, yo - 5)], fill=VERM, width=2); ImageDraw.Draw(par).line([(0, ye - 5), (par.width, ye - 5)], fill=VERM, width=2)
        ImageDraw.Draw(par).ellipse([ie.width + 30, yd - 12, ie.width * 2 - 10, yd + 17], outline=VERM, width=4)
        folha("Erro 4 — as duas páginas de frente em alturas diferentes", f"Volume {R[v]}, p. {n} e {n+1} (no livro, {n+4} e {n+5}). A linha vermelha marca o alto da página da esquerda.",
              [(f"ORIGINAL (folha {f} do scan)", "as duas páginas começam quase na mesma altura", AZUL, moldura(so)),
               ("EDITADO (como o livro aberto)", f"a da direita ficou uns {alt} mm mais {como} que a da esquerda (círculo vermelho)", LARANJA, moldura(par))], A(f"erro-4-par-desalinhado-vol{v}-p{n}.png"))
    # 5. de lado
    dpi = 55; ns = (190, 194, 198); oo, ee, rr = [], [], []
    for n in ns:
        oo.append(moldura(L.orig("3", n, dpi))); im = L.ed("3", n, dpi); w, h = L.mm("3", n)
        import csv
        d = {int(q["p"]): float(q["dir"]) for q in csv.DictReader(open(f"{pasta}/lugar3.csv"))}.get(n)
        if d is None: d = 27.0
        k = dpi / 25.4; g = ImageDraw.Draw(im); y = int(h * .93 * k)
        g.line([((w - d) * k, y), (w * k, y)], fill=VERM, width=4); g.line([((w - d) * k + 4, 60), ((w - d) * k + 4, y + 8)], fill=VERM, width=2)
        g.text(((w - d) * k - 74, y - 14), f"{d/10:.1f} cm".replace(".", ","), fill=VERM, font=fonte(18))
        ee.append(moldura(im)); rr.append(f"p. {n}")
    folha("Erro 5 — o texto mais para um lado numa página do que na outra", "Volume III, p. 190, 194 e 198, todas do lado esquerdo do livro aberto (a dobra fica à direita).",
          [("ORIGINAL (o scan)", "nas três, o texto está quase à mesma distância da dobra", AZUL, lado(oo, rr, 40)),
           ("EDITADO (como sai no PDF)", "a distância do texto até a dobra muda de página para página (medida em vermelho)", LARANJA, lado(ee, rr, 40))], A("erro-5-texto-de-lado.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
