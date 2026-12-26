"""Os prints dos erros da "Noologia geral", no modelo do girar: faixa azul = original, faixa laranja = editado,
o que olhar em vermelho. So le os PDFs; grava em <saida>. As pecas de desenho vem do prints_crise.py, do revisor da Filosofia da crise.
Uso: python prints_noologia.py <pasta com o.pdf e e.pdf> <saida>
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


def main(pasta, saida):
    import numpy as np
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    # 1. TEMA V sumido na p. 185; a p. 189 ao lado mostra como ficou nas outras aberturas
    dpi = 80; so = [L.orig(n, dpi) for n in (185, 189)]; se = [L.ed(n, dpi) for n in (185, 189)]
    elipse(so[0], (27, 26, 54, 38), dpi); elipse(se[0], (23, 31, 50, 43), dpi)
    leg = ["p. 185 (no livro, 193)", "p. 189 (no livro, 197): outra abertura, para comparar"]
    folha("Erro 1 — sumiu a linha \u201cTEMA V\u201d no alto da página 185", "Abertura do Artigo 2, \u201cA fisiologia da dor\u201d.",
          [(O, "as duas aberturas têm \u201cTEMA V\u201d no alto", AZUL, lado([moldura(i) for i in so], leg, 40)),
           (E, "na p. 185 a linha sumiu (círculo vazio); na p. 189 ela ficou", LARANJA, lado([moldura(i) for i in se], leg, 40))], A("erro-1-tema-v-sumido.png"))
    # 2. o numerinho do caderno no pe: 43 certa, 27, 121, 137 e 201 sem ele
    dpi = 130; ns = (43, 27, 121, 137, 201); co, ce = [], []
    for n in ns:
        a, b = L.orig(n, dpi), L.ed(n, dpi)
        elipse(a, (22, 206, 34, 216), dpi, 4); elipse(b, (15 if n not in (201,) else 17, 211, 27 if n != 201 else 29, 221), dpi, 4)
        co.append(moldura(corte(a, (12, 178, 72, 215.9), dpi))); ce.append(moldura(corte(b, (6, 186, 66, 225), dpi)))
    leg = ["p. 43: ficou o 4", "p. 27: sumiu o 3", "p. 121: sumiu o 9", "p. 137: sumiu o 10", "p. 201: sumiu o 14"]
    folha("Erro 2 — sumiu o numerinho do pé em quatro páginas", "É o número do caderno, impresso no canto de baixo a cada 16 páginas. Aqui, só o canto de baixo de cada página.",
          [(O, "o numerinho está nas cinco", AZUL, lado(co, ["p. 43", "p. 27", "p. 121", "p. 137", "p. 201"], 24)),
           (E, "na p. 43 (e em mais nove páginas) ele ficou; na 27, na 121, na 137 e na 201 sumiu", LARANJA, lado(ce, leg, 24))], A("erro-2-numerinho-do-pe.png"))
    # 3. brancas menores: um par certo (96-97) e dois errados
    dpi = 50; ns = (96, 8, 138); eds = []
    for n in ns:
        im = par_dif(L, n, dpi)
        if n != 96:
            w, h = L.ed(n, dpi).size; ImageDraw.Draw(im).rectangle([1, 1, w + 2, h + 2], outline=VERM, width=5)
        eds.append(im)
    folha("Erro 3 — páginas em branco menores que as outras", "São 11 das 16 páginas em branco. Cada desenho é o livro aberto em duas páginas.",
          [(O, "no papel, a página em branco tem o tamanho da página da frente", AZUL, lado([aberto(L, n, dpi) for n in ns], [f"folha {onde(n)[0]} do scan" for n in ns], 40)),
           (E, "a p. 96 saiu certa; a 8 e a 138 (vermelho) saíram 2,5 cm mais estreitas e 3,3 cm mais baixas", LARANJA,
            lado(eds, ["p. 96 e 97: certo", "p. 8 e 9: a 8 é menor", "p. 138 e 139: a 138 é menor"], 40))], A("erro-3-brancas-menores.png"))
    # 4. falta no scan a folha 94-95
    dpi = 85; a = aberto(L, 87, dpi); b = aberto(L, 88, dpi); c = [L.ed(87, dpi), L.ed(88, dpi)]
    caixa(c[0], (25, 195.6, 134, 208.8), dpi); caixa(c[1], (22, 42.6, 132, 55.2), dpi, 3)
    f1, f2 = onde(87)[0], onde(88)[0]
    folha("Falta no scan — as páginas 94 e 95 do livro", "No PDF, seria entre a p. 87 e a p. 88. É o começo do artigo \u201cPsique, alma e espírito\u201d.",
          [(O, f"a folha {f1} do scan acaba na página 93 e a folha {f2} já começa na 96", AZUL, lado([a, b], [f"folha {f1} do scan: páginas 92 e 93", f"folha {f2} do scan: páginas 96 e 97"], 40)),
           (E, "a p. 87 acaba em \u201cé a Noologia.\u201d; a p. 88 começa no meio de outra frase: \u201cTomás de Aquino a todos...\u201d", LARANJA,
            lado([moldura(i) for i in c], ["p. 87 (no livro, 93)", "p. 88 (no livro, 96)"], 40))], A("falta-no-scan-94-e-95.png"))
    # 5. falta no scan o comeco
    dpi = 80; c = [L.ed(n, dpi) for n in (1, 2, 3)]; caixa(c[1], (23, 40, 105, 96), dpi)
    folha("Falta no scan — o começo do livro", "As duas primeiras folhas do scan e as três primeiras páginas do PDF.",
          [(O, "a folha 1 só tem o título; a folha 2 já começa no meio da lista de obras do autor", AZUL, lado([aberto(L, 1, dpi), aberto(L, 2, dpi)], ["folha 1 do scan", "folha 2 do scan"], 40)),
           (E, "a lista da p. 2 não tem título nem começo; não há página com o autor, a editora e o ano", LARANJA,
            lado([moldura(i) for i in c], ["p. 1", "p. 2 (no livro, 8)", "p. 3 (no livro, 9)"], 40))], A("falta-no-scan-comeco.png"))
    # 6. a folha dividida a mao
    dpi = 70
    folha("Certo — a folha dividida à mão, \u201cTemas noológicos\u201d", "É a folha 65 do scan; no PDF, as páginas 128 e 129 (no livro, 136 e 137).",
          [(O, "não há sombra da dobra no meio para o programa achar onde dividir", AZUL, aberto(L, 128, dpi)),
           (E, "a página em branco e a do título saíram inteiras, do tamanho das outras, com o título no meio", LARANJA, par_dif(L, 128, dpi))], A("certo-folha-dividida-a-mao.png"))
    # 7. o texto mais para o pe: linhas e cotas so depois de medir
    n = 124; dpi = 62; k = dpi / 25.4; f = fonte(24); so = render(L.o[onde(n)[0] - 1], dpi); p = par(L, n, dpi); y = lambda mm: int(mm * k)
    def bloco(im, x0, x1):
        m = (np.asarray(im.convert("L"))[:, int(x0):int(x1)] < 110).mean(1); w = np.where(m > .06)[0]; return int(w[0]), int(w[-1])
    a0, a1 = bloco(so, so.width * .15, so.width * .35); b0, b1 = bloco(p, p.width * .15, p.width * .35)
    d = ImageDraw.Draw(so); g = ImageDraw.Draw(p); cm = lambda v: f"{v / k / 10:.1f} cm".replace(".", ",")
    for v in (18.3, 213.6): d.line([(0, y(v)), (so.width, y(v))], fill=VERM, width=2)
    x = int(so.width * .25); cota(d, x, y(18.3), a0, cm(a0 - y(18.3)), f); cota(d, x, a1, y(213.6), cm(y(213.6) - a1), f)
    x = int(p.width * .25); cota(g, x, 0, b0, cm(b0), f); cota(g, x, b1, p.height, cm(p.height - b1), f)
    folha("Observação — o texto fica mais para o pé da página", "Páginas 124 e 125 (no livro, 132 e 133). É assim no livro inteiro.",
          [(O, "as linhas vermelhas são o alto e o pé do papel do livro; acima dele há uma faixa branca da máquina de xerox", AZUL, moldura(so)),
           (E, "o branco de cima ficou bem maior que o do pé", LARANJA, moldura(p))], A("observacao-texto-para-o-pe.png"))
    # 8. do scan: letras falhadas (p. 148)
    dpi = 150
    folha("Do scan — letras falhadas", "Página 148 (no livro, 156), um pedaço do alto, de perto.",
          [(O, "\u201chá apenas\u201d e \u201cimaterialismo\u201d já estão falhados no xerox", AZUL, moldura(corte(L.orig(148, dpi), (14, 28, 126, 78), dpi))),
           (E, "saiu igual; a edição não estragou nem consertou", LARANJA, moldura(corte(L.ed(148, dpi), (22, 34, 134, 84), dpi)))], A("do-scan-letras-falhadas-p148.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
