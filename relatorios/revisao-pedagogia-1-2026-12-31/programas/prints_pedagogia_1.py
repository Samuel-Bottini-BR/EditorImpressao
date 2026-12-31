"""Os prints da entrega, no modelo do girar: faixa azul = a foto, laranja = como esta no PDF, verde = certo. A foto e' levada ao lugar da pagina do
PDF (regua_do_trecho.casada), por isso os dois pedacos mostram exatamente o mesmo lugar. O que olhar vai numa margem branca AO LADO do pedaco
(palavra em vermelho e seta), nunca por cima da letra. Medidas em mm da pagina do PDF. Uso: prints_pedagogia_1.py [nome do print ...]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
from nucleo import *
from regua_do_trecho import casada
from tinta_fora import pinta
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "prints"); os.makedirs(R, exist_ok=True)
AZUL, LARANJA, VERDE, VERM, CINZA = (40, 90, 200), (215, 105, 10), (30, 130, 60), (215, 20, 20), (130, 130, 130)
fonte = lambda t, n=True: ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf" if n else r"C:\Windows\Fonts\segoeui.ttf", t)
pil = lambda a: Image.fromarray(a if a.ndim == 2 else cv2.cvtColor(a, cv2.COLOR_BGR2RGB)).convert("RGB")


def clara(a):
    """A foto um pouco clareada, por igual, so para se ver no print (a letra nao muda de forma)."""
    a = a.astype(np.float32); t = np.percentile(a, 90); return np.clip(a * 235 / max(t, 1), 0, 255).astype(np.uint8)


def moldura(im, b=2):
    e = Image.new("RGB", (im.width + 2 * b, im.height + 2 * b), CINZA); e.paste(im, (b, b)); return e


def fila(ims, rot, gap=26, t=26):
    f = fonte(t); ws = [max(i.width, int(f.getlength(r)) + 6) for i, r in zip(ims, rot)]
    c = Image.new("RGB", (sum(ws) + gap * (len(ims) - 1), max(i.height for i in ims) + t + 16), "white"); d = ImageDraw.Draw(c); x = 0
    for i, r, w in zip(ims, rot, ws): d.text((x, 0), r, fill=(0, 0, 0), font=f); c.paste(i, (x, t + 12)); x += w + gap
    return c


def folha(tit, sub, fs, nome):
    ft, fs1, fb, fc = fonte(40), fonte(27, False), fonte(33), fonte(27, False)
    W = max([c.width + 50 for *_, c in fs] + [int(ft.getlength(tit)) + 50, int(fs1.getlength(sub)) + 50] + [int(fb.getlength(a)) + 50 for a, *_ in fs] + [int(fc.getlength(b)) + 50 for _, b, *_ in fs])
    t = Image.new("RGB", (W, 122 + sum(c.height + 134 for *_, c in fs)), "white"); d = ImageDraw.Draw(t); d.text((20, 10), tit, fill=(0, 0, 0), font=ft); d.text((20, 66), sub, fill=(70, 70, 70), font=fs1); y = 118
    for a, b, k, c in fs:
        d.rectangle([0, y, W, y + 96], fill=k); d.text((20, y + 5), a, fill="white", font=fb); d.text((20, y + 51), b, fill="white", font=fc); t.paste(c, ((W - c.width) // 2, y + 110)); y += c.height + 134
    t.save(f"{R}/{nome}.png"); print(nome, t.size)


def trecho(im, n, y0, y1, marcas, larg=48, px=15, dpi=300, marg=250):
    """Pedaco da beirada da dobra (par: fim das linhas; impar: comeco), com as palavras a olhar na margem branca ao lado."""
    k = dpi / 25.4; w = im.shape[1]; x0 = int(w - 62 * k) if n % 2 == 0 else int(14 * k); x0 += int((48 - larg) * k) if n % 2 == 0 else 0
    p = pil(im[int(y0 * k):int(y1 * k), x0:x0 + int(larg * k)]).resize((int(larg * px), int((y1 - y0) * px)), Image.LANCZOS); m = moldura(p)
    c = Image.new("RGB", (m.width + marg, m.height), "white"); d = ImageDraw.Draw(c); par = n % 2 == 0; c.paste(m, (0 if par else marg, 0)); f = fonte(27)
    for y, txt in marcas:
        Y = int((y - y0) * px)
        if par: a, b = m.width + 8, m.width + 44; d.line([(a, Y), (b, Y)], fill=VERM, width=5); d.polygon([(a, Y), (a + 15, Y - 9), (a + 15, Y + 9)], fill=VERM); d.text((b + 8, Y - 19), txt, fill=VERM, font=f)
        else: a, b = marg - 8, marg - 44; d.line([(a, Y), (b, Y)], fill=VERM, width=5); d.polygon([(a, Y), (a - 15, Y - 9), (a - 15, Y + 9)], fill=VERM); d.text((b - 8 - f.getlength(txt), Y - 19), txt, fill=VERM, font=f)
    return c


def letra(nome, itens, tit, certa=None, larg=48):
    az, la, rot = [], [], []
    for n, y0, y1, mk in itens:
        a, e = casada(n); az.append(trecho(clara(a), n, y0, y1, mk, larg)); la.append(trecho(e, n, y0, y1, mk, larg)); rot.append(f"página {n}" + (" (certa, em tons de cinza)" if n == certa else ""))
    folha(tit, "Dicionário de pedagogia I: o mesmo pedaço, na foto e no PDF. A palavra em vermelho, ao lado, é a que se deve olhar.",
          [("NA FOTO", "a letra está fora de foco, mas inteira", AZUL, fila(az, rot)), ("NO PDF", "a letra fora de foco saiu quebrada" + (f"; na {certa}, que ficou em tons de cinza, saiu igual à foto" if certa else ""), LARANJA, fila(la, rot))], nome)


def erro_1():
    letra("erro-1-letra-240-144", [(240, 112, 135, [(117.3, "a exempli-"), (121.2, "de mes-"), (131, "cap., § 8.")]), (144, 130, 153, [(133.2, "esperança,"), (137, "agravar"), (141, "obtêm"), (149, "atenção")]), (238, 122, 145, [])], "Letra quebrada: as páginas 240 e 144, e a 238, que está certa", 238, 42)
    letra("erro-1-letra-180-142", [(180, 132, 154, [(135.4, "educada, me-"), (139.3, "de tôda"), (143.3, "social, pois")]), (142, 130, 152, [(135.5, "Entretanto,"), (139.5, "crescimen-"), (143.5, "criança."), (149.6, "herança,")])], "Letra quebrada: as páginas 180 e 142")
    letra("erro-1-letra-164-126", [(164, 134, 156, [(144, "saber assim"), (148, "regras"), (152, "Naturalmente")]), (126, 121, 143, [(127, "imprescindíveis"), (130.8, "liderança"), (137.6, "inteligência")])], "Letra quebrada: as páginas 164 e 126")
    letra("erro-1-letra-47-21", [(47, 95, 117, [(99.4, "mais de duas"), (103.2, "reciprocidade"), (109.6, "amizade"), (113.5, "saliente")]), (21, 172, 194, [(176.8, "quico"), (180.7, "cluir"), (190, "ao estudo")])], "Letra quebrada: as páginas 47 e 21")
    letra("erro-1-letra-11-19", [(11, 11, 33, [(14.8, "Possuímos"), (18.6, "de nossa"), (28.6, "quemas")]), (19, 172, 194, [(178.2, "imediata"), (182.1, "ou"), (186, "de outro"), (189.8, "o ato seria")])], "Letra quebrada: as páginas 11 e 19")
    letra("erro-1-letra-23-25", [(23, 102, 124, [(117, "ou de rebeldia"), (121.2, "dono);")]), (25, 171, 193, [(176.8, "leia"), (185.7, "dono"), (189.5, "berdade")])], "Letra quebrada: as páginas 23 e 25")


def fracas():
    L = [(37, 20, 186.5, "recimento, ninos"), (63, 14, 113, "ASCENDÊNCIA"), (65, 20, 105, "nistra, carácter"), (81, 20, 112, "porcionar"), (85, 14, 105, "pendência"), (89, 16, 108, "o que não"), (190, 92, 187.5, "dentes, dar"),
         (225, 90, 188, "responsabilidade"), (228, 92, 188, "Pode, nenhu-"), (230, 93, 185, "abastança, encham"), (234, 93, 184.5, "convidando-as"), (254, 90, 186, "simpatizantes")]
    k = 300 / 25.4; cs = []; f = fonte(26)
    for n, x, y, t in L:
        c = Image.new("RGB", (640, 330), "white"); d = ImageDraw.Draw(c); d.text((0, 0), f"página {n}:", fill=(0, 0, 0), font=f); d.text((f.getlength(f"página {n}:  "), 0), t, fill=VERM, font=f)
        for i, (im, cor) in enumerate(zip(casada(n), (AZUL, LARANJA))):
            p = pil((clara(im) if i == 0 else im)[int((y - 4.6) * k):int((y + 4.6) * k), int(x * k):int((x + 43) * k)]).resize((628, 134), Image.LANCZOS); d.rectangle([0, 38 + i * 144, 639, 38 + i * 144 + 141], fill=cor); c.paste(p, (6, 42 + i * 144))
        cs.append(c)
    g = Image.new("RGB", (640 * 3 + 50, 345 * 4), "white")
    for i, c in enumerate(cs): g.paste(c, ((i % 3) * 665, (i // 3) * 345))
    folha("As 12 páginas em que a letra saiu só um pouco pior", "Em cada quadro: em cima, com borda azul, a foto; embaixo, com borda laranja, o PDF. Em vermelho, a palavra a olhar.", [("AINDA SE LÊ SEM ESFORÇO", "a letra ficou com falhas que a foto não tem", LARANJA, g)], "erro-1-as-12-mais-leves")


def cota(im, y0, y1, x, t, tam=24):
    d = ImageDraw.Draw(im); d.line([(x, y0), (x, y1)], fill=VERM, width=4)
    for y in (y0, y1): d.line([(x - 9, y), (x + 9, y)], fill=VERM, width=4)
    d.text((x + 13, (y0 + y1) // 2 - 16), t, fill=VERM, font=fonte(tam)); return im


def topo(n, px=2.7, alt=100):
    e = editada(n); t = e < 128; l = np.where(cv2.morphologyEx(t.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))[:, int(45 * MM):int(110 * MM)].sum(1) > 3)[0]; l = l[l > 20 * MM][0] / MM
    p = pil(e[:int(alt * MM)]).resize((int(e.shape[1] / MM * px), int(alt * px)), Image.LANCZOS); return cota(p, 0, int(l * px), int(28 * px), f"{l / 10:.1f} cm".replace(".", ",")), l


def erro_2():
    A, B = [27, 91, 103, 195], [157, 221, 241]; L = dict(zip(A + B, "ABCEDFG")); fa = lambda n: pil(clara(foto(n)[0])[:int(108 * MM)]).resize((int(foto(n)[0].shape[1] / MM * 2.7), int(108 * 2.7)), Image.LANCZOS)
    r = lambda P: [f"p. {n}, letra {L[n]}" for n in P]
    folha("Começos de letra mais altos que no livro", "O alto das páginas em que começa cada letra do dicionário. Em vermelho, a distância da beirada de cima até a letra grande.",
          [("NA FOTO", "as quatro páginas têm o mesmo branco grande no alto", AZUL, fila([moldura(fa(n)) for n in A], r(A), 16)),
           ("NO PDF, AS QUATRO QUE SUBIRAM", "o branco do alto diminuiu, e a página inteira subiu 7 milímetros", LARANJA, fila([moldura(topo(n)[0]) for n in A], r(A), 16)),
           ("NO PDF, AS TRÊS CERTAS", "quem editou acertou estas à mão", VERDE, fila([moldura(topo(n)[0]) for n in B], r(B), 16))], "erro-2-comecos-de-letra"); print({n: round(topo(n)[1], 1) for n in A + B})


def aberto(n, px=2.6):
    """n par a esquerda e n + 1 a direita, presas na dobra pelo alto, como no livro aberto."""
    ps = [moldura(pil(editada(m)).resize((int(editada(m).shape[1] / MM * px), int(editada(m).shape[0] / MM * px)), Image.LANCZOS)) for m in (n, n + 1)]
    c = Image.new("RGB", (int(172 * px) + ps[1].width, max(p.height for p in ps) + 4), (225, 225, 225)); x = int(170 * px); c.paste(ps[0], (x - ps[0].width, 0)); c.paste(ps[1], (x + 2, 0)); d = ImageDraw.Draw(c); r = doc("e")[n - 1].rect
    t = f"{r.width / 72 * 2.54:.1f} x {r.height / 72 * 2.54:.1f} cm".replace(".", ","); d.text((x - ps[0].width // 2 - fonte(28).getlength(t) // 2, 250), t, fill=VERM, font=fonte(28)); return c


def erro_3():
    f = lambda n: pil(clara(cinza(doc("o")[onde(n)[0] - 1], 66))); A, B = [2, 26], [90, 102]; r = lambda P: [f"p. {n} (em branco) e p. {n + 1}" for n in P]
    folha("Páginas em branco de outro tamanho", "O livro aberto. As quatro páginas em branco estão à esquerda, com o tamanho escrito em vermelho.",
          [("NO PDF", "três são mais estreitas que a da frente, e a 90 é mais larga; as quatro são mais baixas", LARANJA, fila([aberto(n) for n in A], r(A))), ("NO PDF, AS OUTRAS DUAS", "a página da frente mede 15,0 x 20,6 cm", LARANJA, fila([aberto(n) for n in B], r(B))),
           ("NO PDF, A CERTA", "a 194 também está em branco, e saiu do tamanho das outras", VERDE, fila([aberto(194)], ["p. 194 (em branco) e p. 195"]))], "erro-3-brancas-de-outro-tamanho")
    folha("As cinco páginas em branco, na foto", "Estão mesmo em branco no livro. As manchas são a sombra da letra do outro lado do papel.", [("NA FOTO", "a página da esquerda é a que está em branco", AZUL, fila([moldura(f(n)) for n in (2, 26)], ["p. 2", "p. 26"])), ("NA FOTO, AS OUTRAS TRÊS", "na 194 está colado, ao contrário, o pedaço de papel que falta na 195", AZUL, fila([moldura(pil(clara(cinza(doc('o')[onde(n)[0] - 1], 44)))) for n in (90, 102, 194)], ["p. 90", "p. 102", "p. 194"]))], "certo-brancas-na-foto")


def mao():
    P = [101, 256, 241, 188]; v = []; e = []
    for n in P: im = pinta(n, False); v.append(moldura(pil(im).resize((440, int(im.shape[0] * 440 / im.shape[1])), Image.LANCZOS))); x = pil(editada(n)); e.append(moldura(x.resize((440, int(x.height * 440 / x.width)), Image.LANCZOS)))
    r = [f"página {n}" for n in P]; folha("Cortadas à mão: o que ficou de fora", "Quatro das 30 páginas. Em vermelho, o que a edição tirou. As únicas letras vermelhas são da página vizinha, que está inteira no lugar dela.", [("NA FOTO", "o vermelho é só a sombra da dobra, a beirada e a página vizinha", AZUL, fila(v, r)), ("NO PDF", "primeiras linhas, últimas linhas e números de página inteiros", VERDE, fila(e, r))], "certo-cortadas-a-mao")


def fotografias():
    for P, k in (((61, 62, 79, 80), "a"), ((129, 130, 147, 148), "b")):
        v = [moldura(pil(clara(foto(n)[0])).resize((440, int(foto(n)[0].shape[0] * 440 / foto(n)[0].shape[1])), Image.LANCZOS)) for n in P]; e = [moldura(pil(editada(n)).resize((440, int(editada(n).shape[0] * 440 / editada(n).shape[1])), Image.LANCZOS)) for n in P]; r = [f"página {n}" for n in P]
        folha("As páginas de fotografia" + (": 61, 62, 79 e 80" if k == "a" else ": 129, 130, 147 e 148"), "Inteiras, em tons de cinza, sem mancha preta e sem pedaço comido. As legendas se leem.", [("NA FOTO", "como está no livro", AZUL, fila(v, r)), ("NO PDF", "a fotografia inteira" + ("; a 130 está reta" if k == "b" else ""), VERDE, fila(e, r))], f"certo-fotografias-{k}")


def metades():
    f = lambda n: moldura(pil(clara(cinza(doc("o")[n - 1], 62)))); folha("O que ficou fora do PDF", "A folha 1 inteira, a metade esquerda da folha 2 e a metade direita da folha 130.", [("NA FOTO, FOLHA 1", "a capa de pano, pelo lado de fora: não se imprime", AZUL, fila([moldura(pil(cinza(doc("o")[0], 62)))], ["folha 1"])), ("NA FOTO, FOLHAS 2 E 130", "a esquerda da folha 2 e a direita da 130 estão em branco", AZUL, fila([f(2), f(130)], ["folha 2", "folha 130"]))], "certo-o-que-saiu")


def rasgo():
    a, e = casada(195); k = 300 / 25.4; c = (slice(int(80 * k), int(126 * k)), slice(int(24 * k), int(84 * k))); g = lambda im: moldura(pil(im[c]).resize((780, 598), Image.LANCZOS)); h = pil(cv2.imread(f"{S}/frag-a.png")); h = moldura(h.resize((int(h.width * 598 / h.height), 598), Image.LANCZOS))
    folha("Página 195: o rasgo é do exemplar", "O papel está rasgado, e alguém escreveu à caneta as palavras que faltam. O pedaço que falta ainda existe.", [("NA FOTO", "falta uma palavra antes de \"mento progressivo\"", AZUL, fila([g(clara(a)), h], ["página 195", "o pedaço que falta, colado na 194 (virado, para dar para ler)"])), ("NO PDF", "igual à foto; só o \"i\" de \"dispor-se\", já apagado na foto, ficou mais falhado", VERDE, fila([g(e)], ["página 195"]))], "certo-rasgo-da-195")


def rosto():
    a, e = casada(3, 150); r = lambda im: moldura(pil(im).resize((620, int(im.shape[0] * 620 / im.shape[1])), Image.LANCZOS)); folha("A folha de rosto (página 3)", "A fita e o rabisco já estão no exemplar.", [("NA FOTO E NO PDF", "à esquerda a foto, à direita o PDF: sobraram pontas do rabisco no alto; nenhuma letra se perdeu", VERDE, fila([r(clara(a)), r(e)], ["na foto", "no PDF"]))], "certo-folha-de-rosto")


def miudezas():
    L = [(124, 94, 131, 38, 10, 'p. 124: o tracinho de "con-"'), (4, 30, 173, 80, 10, 'p. 4: o risco fino embaixo de "RESERVADOS"'), (183, 80, 10, 50, 27, "p. 183: o risco de lápis"), (62, 68, 181, 62, 11, "p. 62: a legenda da fotografia")]; k = 300 / 25.4; v = []; e = []
    for n, x, y, w, h, _ in L:
        q = 14 if n == 124 else 11 if n == 62 else 9
        for im, o, s in zip(casada(n), (v, e), (0, 1)): o.append(moldura(pil((clara(im) if s == 0 else im)[int(y * k):int((y + h) * k), int(x * k):int((x + w) * k)]).resize((w * q, h * q), Image.LANCZOS)))
    r = [t for *_, t in L]; folha("Quatro miudezas", "O mesmo pedaço, na foto e no PDF.", [("NA FOTO", "o tracinho está fraco, o risco fino está inteiro, o lápis é cinza claro, e a legenda está inteira", AZUL, fila(v, r)), ("NO PDF", "o tracinho sumiu, o risco fino ficou falhado, o lápis ficou preto, e a legenda ficou falhada", LARANJA, fila(e, r))], "miudezas")


T = dict(erro_1=erro_1, fracas=fracas, erro_2=erro_2, erro_3=erro_3, mao=mao, fotografias=fotografias, metades=metades, rasgo=rasgo, rosto=rosto, miudezas=miudezas)
for q in sys.argv[1:] or T: T[q]()
