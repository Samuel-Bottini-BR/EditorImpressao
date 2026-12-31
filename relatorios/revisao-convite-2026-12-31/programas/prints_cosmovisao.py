"""Os prints de "Filosofia e cosmovisão", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py. As medidas escritas nas imagens vem do cab.csv, do
pinta.txt (pinta_ao_lado.py) e do quem.csv (quem_manda_no_tamanho.py). Uso: python prints_cosmovisao.py <rascunho> <saida>
"""
import os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, corte, elipse, folha, fonte, lado, moldura, render
from cortadas_a_mao import QUAIS, sumido
from lado_a_lado import LINHA, metade, onde
from o_que_sumiu import cinza, encaixe
import fitz
pasta, saida = sys.argv[1:3]; os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)


def frente(a, b):
    """O livro aberto: a par a esquerda, a impar a direita, presas pelo alto."""
    a, b = moldura(a), moldura(b); t = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), "white")
    t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0)); return t


def aberta(f, dpi, linha=False, circulos=()):
    im = render(L.o[f - 1], dpi)
    if linha: x = int(LINHA[f - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
    for c in circulos: elipse(im, c, dpi, 3)
    return moldura(im)


def desce(im, y, dpi, x0=3, x1=11):
    """Seta em pe, na beirada branca, do alto da folha ate a altura y (mm) da primeira linha; a medida ao lado do meio."""
    k = dpi / 25.4; d = ImageDraw.Draw(im); x = int(x0 * k) + 6; b = int(y * k)
    d.line([(x, 2), (x, b)], fill=VERM, width=3)
    for z in (2, b): d.line([(x - 5, z), (x + 5, z)], fill=VERM, width=3)
    d.text((x + 9, b // 2 - 10), f"{y / 10:.1f} cm".replace(".", ","), fill=VERM, font=fonte(16)); return im


def lados(im, e, d, dpi, y, W=123.2):
    """Duas setas deitadas, no branco dos lados do texto, na altura y (mm), onde nao ha nada impresso."""
    k = dpi / 25.4; g = ImageDraw.Draw(im); f = fonte(15); y = int(y * k)
    for a, b in ((0, e), (d, W)):
        A1, B1 = int(a * k) + 2, int(b * k) - 3; g.line([(A1, y), (B1, y)], fill=VERM, width=3)
        for z in (A1, B1): g.line([(z, y - 5), (z, y + 5)], fill=VERM, width=3)
        t = f"{(b - a) / 10:.1f} cm".replace(".", ","); g.text((max(3, (A1 + B1 - f.getlength(t)) / 2), y + 6), t, fill=VERM, font=f)
    return im


leg = lambda ps: [f"p. {p} e {p + 1}" for p in ps]; fl = lambda p: onde(p)[0]
ab = lambda ps, dpi, **k: lado([aberta(fl(p), dpi, **k) for p in ps], leg(ps), 22, 18)
d = 72
# 1 aberturas
Y = {32: 37.4, 33: 24.0, 42: 24.6, 43: 36.7, 56: 36.7, 57: 24.4, 160: 37.1, 161: 23.2}   # primeira linha impressa: alto_das_aberturas.py
for arq, ps in (("erro-1-aberturas-1.png", (32, 42)), ("erro-1-aberturas-2.png", (56, 160))):
    folha("Erro 1 — a página em que começa capítulo saiu alta demais", "Páginas " + ", ".join(leg(ps)).replace("p. ", "") + " do PDF. A seta vai do alto da folha até a primeira linha impressa.",
          [(O, "no scan, o número do capítulo fica de 2,3 a 2,5 cm mais baixo que o cabeçalho da página ao lado", AZUL, ab(ps, d)),
           (E, "no PDF, fica só 1,2 a 1,4 cm mais baixo: a abertura inteira subiu cerca de 1 cm, e acaba antes da outra", LARANJA,
            lado([frente(desce(L.ed(p, d), Y[p], d), desce(L.ed(p + 1, d), Y[p + 1], d)) for p in ps], leg(ps), 22, 18))], A(arq))
# 2 pinta do scanner
def pinta(p, fim=1):
    """A pinta, circulada, na pagina p do PDF (lugar medido por pinta_ao_lado.py)."""
    return {153: (107, 48, 114, 55), 165: (108, 51, 115, 58), 178: (9, 149, 16, 156), 31: (35, 3, 43, 11)}[p]
ps = (152, 164)
def no_scan(p, box):
    f, l = onde(p); r = metade(L.o[f - 1], l); M, q = encaixe(cinza(L.e[p - 1]), cinza(L.o[f - 1], r)); k = 150 / 25.4
    c = M @ np.array([(box[0] + box[2]) / 2 * k, (box[1] + box[3]) / 2 * k, 1]); x, y = c[0] / k + r.x0 * 25.4 / 72, c[1] / k; return (x - 4.5, y - 4.5, x + 4.5, y + 4.5)
folha("Erro 2 — uma pinta do scanner tirou o texto do lugar, para o lado", "Páginas 152 e 153, 164 e 165 do PDF. O texto que saiu do lugar é o da página da direita.",
      [(O, "no círculo, a pinta: é sujeira do vidro do scanner, e aparece no mesmo lugar em muitas folhas", AZUL, lado([aberta(fl(p), d, circulos=[no_scan(p + 1, pinta(p + 1))]) for p in ps], leg(ps), 22, 18)),
       (E, "o programa contou a pinta como texto e centrou os dois juntos: sobrou pouco branco do lado da costura e muito do lado de fora", LARANJA,
        lado([frente(L.ed(p, d), elipse(lados(L.ed(p + 1, d), e, x, d, 9), pinta(p + 1), d, 3)) for p, e, x in ((152, 12.7, 98.6), (164, 11.3, 97.4))], leg(ps), 22, 18))], A("erro-2-pinta-para-o-lado.png"))
# 1b. a pagina curta que desceu
folha("Erro 1 — a página curta, de fim de capítulo, saiu baixa demais", "Páginas 30 e 31 do PDF. A seta vai do alto da folha até o cabeçalho.",
      [(O, "no scan, os dois cabeçalhos estão quase na mesma altura", AZUL, lado([aberta(fl(30), d)], leg((30,)), 22, 18)),
       (E, "no PDF, o da direita ficou 1,5 cm mais baixo", LARANJA, lado([frente(desce(L.ed(30, d), 21.8, d), desce(L.ed(31, d), 36.6, d))], leg((30,)), 22, 18))], A("erro-1-pagina-curta.png"))
# 3 cortadas a mao fora do lugar
ps = (24, 52); Y3 = {24: 10.7, 25: 20.0, 52: 24.6, 53: 19.3}
folha("Erro 3 — cortadas à mão, com o texto mais alto que o da página ao lado", "Páginas 24 e 25, 52 e 53 do PDF. As cortadas à mão são a 24 e a 53. A seta vai do alto da folha até o cabeçalho.",
      [(O, "no scan, os cabeçalhos das duas páginas estão quase na mesma altura", AZUL, lado([aberta(fl(p), d) for p in ps], leg(ps), 22, 18)),
       (E, "a 24 ficou 9 milímetros mais alta que a 25, e a 53 ficou pouco mais de 5 milímetros mais alta que a 52", LARANJA,
        lado([frente(desce(L.ed(p, d), Y3[p], d), desce(L.ed(p + 1, d), Y3[p + 1], d)) for p in ps], leg(ps), 22, 18))], A("erro-3-a-mao-altura.png"))
ps = (116,); T117 = (47.1, 98.2)
folha("Erro 3 — cortada à mão, com o título fora do meio", "Página 117 do PDF, a folha de título da segunda parte. À esquerda dela, a 116, em branco.",
      [(O, "no scan, o título está no meio da página dele", AZUL, lado([aberta(fl(116), d)], leg(ps), 22, 18)),
       (E, "no PDF, saiu 1,1 cm para a direita do meio. A 116, em branco, saiu mais estreita e mais baixa (erro 5)", LARANJA, lado([frente(L.ed(116, d), lados(L.ed(117, d), *T117, d, 125))], leg(ps), 22, 18))], A("erro-3-a-mao-titulo.png"))
# 4 folha maior
def alto_do_corte(p, y0, y1):
    k = d / 25.4; im = L.ed(p, d); g = ImageDraw.Draw(im); x = im.width - 14
    for y in (y0, y1): g.line([(6, int(y * k)), (im.width - 6, int(y * k))], fill=VERM, width=2)
    return moldura(im)
folha("Erro 4 — a folha do livro ficou maior por causa da página 24", "Páginas 24, 33 e 165 do PDF. As três têm 12,3 por 19,4 cm, como o livro todo.",
      [(E, "entre os dois riscos, o que foi cortado à mão na 24: com o branco e a sujeira do pé, 18,4 cm de altura. Na 33, só o texto: 16,2 cm. Na 165, a pinta no círculo alargou a folha", LARANJA,
        lado([alto_do_corte(24, 5, 189.2), alto_do_corte(33, 22, 188), moldura(elipse(L.ed(165, d), pinta(165), d, 3))], ["p. 24", "p. 33", "p. 165"], 30, 18))], A("erro-4-folha-maior.png"))
# 5 em branco menores
ps = (10, 4)
folha("Erro 5 — páginas em branco menores que as outras", "Páginas 10 e 11, com a 10 em branco. Ao lado, a 4 e a 5: a 4 também está em branco e tem o tamanho certo.",
      [(O, "no scan, todas as folhas têm o mesmo tamanho", AZUL, lado([aberta(fl(p), d) for p in ps], leg(ps), 22, 18)),
       (E, "a 10 saiu com 12,3 por 17,8 cm; o resto do livro tem 12,3 por 19,4", LARANJA, lado([frente(L.ed(p, d), L.ed(p + 1, d)) for p in ps], leg(ps), 22, 18))], A("erro-5-em-branco-menor.png"))
# 6 torta
folha("Erro 6 — a página 74 saiu torta", "Página 74 do PDF, a 78 do livro. A inclinação é de cerca de 1 grau e meio.",
      [(O, "já é torta no scan", AZUL, lado([aberta(fl(74), 95)], leg((74,)), 22, 18)),
       (E, "o programa não endireitou. À direita, a 75, reta", LARANJA, lado([frente(L.ed(74, 95), L.ed(75, 95))], leg((74,)), 22, 18))], A("erro-6-torta.png"))
# dividida fora da dobra, sem estrago
for i, (ps, fr) in enumerate((((10, 116), "a linha vermelha é onde o programa dividiu. A dobra são os risquinhos em pé: ficou a 4,7 cm dela na 10 e 11, e a 5,3 cm na 116 e 117"),
                 ((32, 132), "a linha vermelha é onde o programa dividiu. A dobra é o risco em pé, a cerca de 1 centímetro dela, como na maioria das 72 folhas")), 1):
    folha("Folhas divididas fora da dobra, sem estrago", "Páginas " + ", ".join(leg(ps)).replace("p. ", "") + " do PDF.",
          [(O, fr, AZUL, lado([aberta(fl(p), d, True) for p in ps], leg(ps), 22, 18)),
           (E, "nenhuma letra cortada", LARANJA, lado([frente(L.ed(p, d), L.ed(p + 1, d)) for p in ps], leg(ps), 22, 18))], A(f"fora-da-dobra-{i}.png"))
# certo: as cortadas a mao
def saiu(n):
    s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * d); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
G = [QUAIS[i:i + 5] for i in range(0, 25, 5)] + [QUAIS[25:29], QUAIS[29:]]
for i, ps in enumerate(G, 1):
    lg = [f"p. {n}" for n in ps]
    folha("Certo — as páginas cortadas à mão não perderam texto", "Páginas " + ", ".join(map(str, ps[:-1])) + f" e {ps[-1]} do PDF.",
          [(O, "em vermelho, o que não foi para o PDF: faixa preta, furos da espiral, risco da dobra, pedaço da página vizinha e pintas" + ("; na 96, também parte do carimbo e um número escrito à mão, de lado" if 96 in ps else ""), AZUL, lado([saiu(n) for n in ps], lg, 22, 18)),
           (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, d)) for n in ps], lg, 22, 18))], A(f"certo-cortadas-a-mao-{i}.png"))
def ori(n, m, dp):
    """O mesmo pedaco no scan, pelo encaixe do o_que_sumiu.py."""
    f, l = onde(n); r = metade(L.o[f - 1], l); M, _ = encaixe(cinza(L.e[n - 1]), cinza(L.o[f - 1], r)); k = 150 / 25.4
    c = np.array([[m[0], m[2], m[0], m[2]], [m[1], m[1], m[3], m[3]], [1 / k] * 4]) * k; q = (M @ c) / k; x0, y0 = q.min(1); im = L.orig(n, dp); K = dp / 25.4
    t = Image.new("RGB", (int((m[2] - m[0]) * K), int((m[3] - m[1]) * K)), "white"); t.paste(im, (-int(x0 * K), -int(y0 * K))); return moldura(t)
def dupla(arq, tit, sub, so, fr1, fr2, dp=110, marcas={}):
    """Pedacos {pagina: (x0, y0, x1, y1) mm do PDF}: em cima o scan, embaixo o PDF; marcas = {pagina: elipse em mm do pedaco}."""
    m = lambda im, n: elipse(im, marcas[n], dp, 3) if n in marcas else im; lg = [f"p. {n}" for n in so]
    folha(tit, sub, [(O, fr1, AZUL, lado([m(ori(n, z, dp), n) for n, z in so.items()], lg, 20, 18)),
                     (E, fr2, LARANJA, lado([m(moldura(corte(L.ed(n, dp), z, dp)), n) for n, z in so.items()], lg, 20, 18))], A(arq))
dupla("certo-nota-da-74-e-vii-da-109.png", "Certo — a nota do pé da 74 e o \"VII\" da 109 estão inteiros", "Páginas 74 e 109 do PDF.",
      {74: (8, 140, 118, 192), 109: (8, 20, 118, 72)}, "como está no scan", "a nota, com as três linhas; o número do capítulo e o título")
folha("Certo — a escrita da p. 2 e o carimbo da p. 96", "Páginas 2 e 96 do PDF (a 96 é a 100 do livro).",
      [(O, "p. 2: um número escrito à mão pela biblioteca. p. 96: o carimbo, em volta do número da página", AZUL, lado([moldura(L.orig(n, d)) for n in (2, 96)], ["p. 2", "p. 96"], 22, 18)),
       (E, "na 2, o número não cobre texto; na 96, o carimbo encosta no \"100\" e no começo da primeira linha, e dá para ler", LARANJA, lado([moldura(L.ed(n, d)) for n in (2, 96)], ["p. 2", "p. 96"], 22, 18))], A("certo-carimbo-e-escrita.png"))
folha("Certo — a folha de rosto e a metade tirada", "Página 1 do PDF, que é a folha 2 do scan, e a última folha do scan, a 133.",
      [(O, "a folha de rosto já foi fotografada sem o alto: o nome do autor não está aí. Na 133, a metade direita está em branco", AZUL, lado([aberta(2, d), aberta(133, d)], ["folha 2", "folha 133"], 22, 18)),
       (E, "nada da folha de rosto se perdeu; saiu só a metade em branco da 133", LARANJA, lado([moldura(L.ed(1, d)), moldura(L.ed(264, d))], ["p. 1", "p. 264"], 22, 18))], A("certo-rosto-e-metade-tirada.png"))
dupla("certo-letra-fina.png", "Certo — a letra fina das primeiras folhas continua legível", "Páginas 20, 38 e 85 do PDF, ampliadas.",
      {20: (15, 90, 80, 130), 38: (45, 110, 110, 150), 85: (12, 140, 77, 180)}, "no scan, a letra é clara e falha em alguns pontos", "no PDF, fica um pouco mais encorpada; acentos e vírgulas continuam lá, e as falhas são as mesmas", 170)
# as manchas (lugar medido: abertura 6x6 na tinta do PDF) e as linhas falhadas (lidas numa regua sobre a pagina), em mm do PDF
B = {217: (12, 136, 68, 161), 220: (54, 138, 110, 163), 223: (40, 45, 96, 70), 224: (24, 144, 80, 169), 247: (56, 145, 112, 170),
     97: (12, 84, 112, 107), 128: (12, 164, 112, 187), 129: (12, 160, 112, 183), 130: (12, 18, 112, 41), 131: (12, 18, 112, 41), 202: (12, 84, 112, 107)}
dupla("do-scan-manchas.png", "Do scan — uma mancha preta sobre letras", "Páginas 217, 220, 223, 224 e 247 do PDF, ampliadas.",
      {n: B[n] for n in (217, 220, 223, 224, 247)}, "a mancha já está no scan", "igual: a edição não piorou", 110)
for i, ps in enumerate(((97, 128, 129), (130, 131)), 1):
    dupla(f"do-scan-linhas-falhadas-{i}.png", "Do scan — linhas falhadas", "Páginas " + ", ".join(map(str, ps[:-1])) + f" e {ps[-1]} do PDF, ampliadas.",
          {n: B[n] for n in ps}, "as falhas já estão no scan", "iguais: a edição não piorou", 130)
dupla("do-scan-linha-de-cabeca-para-baixo.png", "Do livro — uma linha de cabeça para baixo na p. 202", "Página 202 do PDF, a 206 do livro.",
      {202: B[202]}, "erro da gráfica: a linha já saiu assim no livro impresso", "igual ao scan", 150)
