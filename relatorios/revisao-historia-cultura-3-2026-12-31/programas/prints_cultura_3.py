"""Os prints de "Filosofia e história da cultura - Volume III", no modelo do girar: faixa azul = original, faixa laranja = editado, o que
olhar em vermelho. So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py. As alturas escritas nas imagens sao
medidas aqui, na hora, por alto_das_aberturas.py (primeira linha impressa; no scan, a partir do alto do papel). Setas e circulos ficam no
branco: nada impresso e coberto. Uso: python prints_cultura_3.py <rascunho com o.pdf e e.pdf> <saida>
"""
import os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alto_das_aberturas import papel, primeira
from altura_dos_pares import alto
from cortadas_a_mao import sumido
from desenho_dos_prints import AZUL, LARANJA, O, E, VERM, Livro, corte, elipse, folha, fonte, lado, moldura, par_dif, render
from lado_a_lado import LINHA, livro, metade, onde
from o_que_sumiu import cinza, encaixe
pasta, saida = sys.argv[1:3]; os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n); d = 72
TRES, MENOS = (7, 43, 165), (35, 157)


def seta(im, x, y0, y1, dpi, txt=None):
    """Seta em pe em x, de y0 a y1 (mm), com a medida a direita, no alto do trecho."""
    k = dpi / 25.4; g = ImageDraw.Draw(im); x = int(x * k); a, b = int(y0 * k) + 2, int(y1 * k); g.line([(x, a), (x, b)], fill=VERM, width=3)
    for z in (a, b): g.line([(x - 6, z), (x + 6, z)], fill=VERM, width=3)
    g.text((x + 9, (a + b) // 2 - 10), txt or f"{(y1 - y0) / 10:.1f} cm".replace(".", ","), fill=VERM, font=fonte(16)); return im


def deitada(im, y, x0, x1, dpi, txt):
    k = dpi / 25.4; g = ImageDraw.Draw(im); y = int(y * k); a, b = int(x0 * k) + 2, int(x1 * k) - 3; g.line([(a, y), (b, y)], fill=VERM, width=3)
    for z in (a, b): g.line([(z, y - 6), (z, y + 6)], fill=VERM, width=3)
    g.text((b + 9, y - 11), txt, fill=VERM, font=fonte(16)); return im


def ed_seta(n, dpi=d): return moldura(seta(L.ed(n, dpi), 6, 0, primeira(L.o, L.e, n)[0], dpi))


def scan_seta(n, dpi=d):
    """A folha inteira do scan, com a seta do alto do papel ate a primeira linha da pagina impar n."""
    f = onde(n)[0]; im = render(L.o[f - 1], dpi); w = im.width * 25.4 / dpi; t = papel(L.o, n)
    return moldura(seta(im, w * LINHA[f - 1] + 9, t, primeira(L.o, L.e, n)[1], dpi))


def ori(n, m, dp):
    """O mesmo pedaco (mm do PDF) no scan, pelo encaixe do o_que_sumiu.py."""
    f, l = onde(n); r = metade(L.o[f - 1], l); M, _ = encaixe(cinza(L.e[n - 1]), cinza(L.o[f - 1], r)); k = 150 / 25.4
    c = np.array([[m[0], m[2], m[0], m[2]], [m[1], m[1], m[3], m[3]], [1 / k] * 4]) * k; q = (M @ c) / k; x0, y0 = q.min(1); im = L.orig(n, dp); K = dp / 25.4
    t = Image.new("RGB", (int((m[2] - m[0]) * K), int((m[3] - m[1]) * K)), "white"); t.paste(im, (-int(x0 * K), -int(y0 * K))); return moldura(t)


leg = lambda n: f"p. {n}"
def reta(im, y, x0, x1, dpi):
    """Linha deitada, bem reta, logo abaixo de um titulo (y em mm, no branco)."""
    k = dpi / 25.4; ImageDraw.Draw(im).line([(int(x0 * k), int(y * k)), (int(x1 * k), int(y * k))], fill=VERM, width=3); return im


PAG = 202.4
# 1 comecos de capitulo
folha("Erro 1 — três começos de capítulo saíram mais altos do que no livro", "Páginas 43 e 165 do PDF. Ao lado, a 87, que ficou no lugar certo. A seta vai do alto da folha até o título.",
      [(O, "no scan, o título dos três capítulos fica quase na mesma altura do papel", AZUL, lado([scan_seta(n, 58) for n in (43, 165, 87)], ["p. 43", "p. 165", "p. 87 (certa)"], 22, 18)),
       (E, "a página inteira subiu: o título da 43 e o da 165 ficaram perto de 8 milímetros mais altos que o da 87", LARANJA, lado([ed_seta(n) for n in (43, 165, 87)], ["p. 43", "p. 165", "p. 87 (certa)"], 22, 18))], A("erro-1-comecos-mais-altos.png"))
folha("Erro 1 — as três páginas, e as duas que subiram menos", "Páginas 7, 43, 165, 35 e 157 do PDF, e três certas, a 87, a 141 e a 185, para comparar.",
      [(E, "7, 43 e 165: subiram de 7 a 11 milímetros. 35 e 157: 3 e 4 milímetros, e não contei como erro", LARANJA, lado([ed_seta(n, 56) for n in TRES + MENOS], list(map(leg, TRES + MENOS)), 16, 18)),
       (E, "as certas, cortadas à mão: o título está a 4,4 centímetros ou mais", LARANJA, lado([ed_seta(n, 56) for n in (87, 141, 185)], ["p. 87 (certa)", "p. 141 (certa)", "p. 185 (certa)"], 16, 18))], A("erro-1-todas.png"))
# 2 a 97 baixa: seta do alto da folha ate o cabecalho e da ultima linha ate o pe
import csv
R = {int(r["p"]): r for r in csv.DictReader(open(pasta + "/lugar_papel.csv"))}; CAB = lambda n: alto(L.e[n - 1])
def aberto_ed(n, dpi=d):
    im = par_dif(L, n, dpi); k = dpi / 25.4; w = L.e[n - 1].rect.width * 25.4 / 72 + 10 / k
    for m, x in ((n, 8), (n + 1, w + 6)): seta(im, x, float(R[m]["pe"]), PAG, dpi)
    return im
folha("Erro 2 — a página 97 ficou mais baixa que a da frente", "Páginas 96 e 97 do PDF, abertas. Ao lado, as páginas 94 e 95, que estão certas. A seta vai da última linha até a beirada de baixo.",
      [(O, "no scan, o texto da 97 começa até um pouco mais alto que o da 96", AZUL, lado([moldura(render(L.o[onde(n)[0] - 1], 62)) for n in (96, 94)], ["p. 96 e 97", "p. 94 e 95"], 22, 18)),
       (E, "por causa do carimbo, a 97 ficou 8 milímetros mais baixa que a 96, e a última linha, a 9 milímetros da beirada", LARANJA, lado([aberto_ed(n) for n in (96, 94)], ["p. 96 e 97", "p. 94 e 95 (certas)"], 22, 18))], A("erro-2-pagina-97-mais-baixa.png"))
# 3 texto para o lado: a linha da divisao fora da dobra
def divisao(fl, dpi=58):
    """A folha do scan com a linha da divisao em vermelho, so no branco de cima e de baixo (nao cobre nada impresso)."""
    im = render(L.o[fl - 1], dpi); g = ImageDraw.Draw(im); x = int(im.width * LINHA[fl - 1]); g.line([(x, 0), (x, im.height)], fill=VERM, width=2); return moldura(im)
def margem(n, dpi=d):
    y = 150 if n == 190 else 193; return moldura(deitada(L.ed(n, dpi), y, 0, float(R[n]["esq"]), dpi, f"{float(R[n]['esq']) / 10:.1f} cm".replace(".", ",")))
folha("Erro 3 — três páginas com o texto para o lado", "Páginas 182, 190 e 192 do PDF. Ao lado, a 180, que está certa. A seta vai da beirada da folha até o texto.",
      [(O, "a linha vermelha é onde o programa dividiu a folha: nas três, 1 centímetro à direita da dobra; na certa, em cima dela", AZUL, lado([divisao(f) for f in (95, 99, 100, 94)], ["folha 95 (p. 182 e 183)", "folha 99 (p. 190 e 191)", "folha 100 (p. 192 e 193)", "folha 94, certa (p. 180 e 181)"], 18, 16)),
       (E, "o texto ficou de 6 a 8 milímetros mais perto da beirada de fora que nas outras páginas", LARANJA, lado([margem(n) for n in (182, 190, 192, 180)], ["p. 182", "p. 190", "p. 192", "p. 180 (certa)"], 20, 18))], A("erro-3-texto-para-o-lado.png"))
# certo
def saiu(n, dpi=d):
    s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(PAG / 25.4 * dpi); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
ps = (14, 51, 58, 131, 163)
folha("Certo — as páginas cortadas à mão não perderam texto", "Cinco das 34: as páginas 14, 51, 58, 131 e 163 do PDF.",
      [(O, "em vermelho, o que não foi para o PDF: a sombra da dobra e das beiradas, e pedaço da página vizinha", AZUL, lado([saiu(n) for n in ps], list(map(leg, ps)), 18, 18)),
       (E, "os títulos, os números, o quadro e a nota do pé saíram inteiros", LARANJA, lado([moldura(L.ed(n, d)) for n in ps], list(map(leg, ps)), 18, 18))], A("certo-cortadas-a-mao.png"))
aberta = lambda f, dpi=66: moldura(render(L.o[f - 1], dpi))
folha("Certo — as folhas repetidas do scan", "Folhas 22 e 23, 25 e 26, 38 e 39 do scan: em cima a que saiu, embaixo a que ficou.",
      [("TIRADAS", "cada uma é a mesma folha do livro que está embaixo dela", AZUL, lado([aberta(f) for f in (22, 25, 38)], ["folha 22", "folha 25", "folha 38"], 22, 18)),
       ("FICARAM", "inteiras e tão boas quanto as outras: páginas 42 e 43, 46 e 47, 70 e 71 do PDF", LARANJA, lado([aberta(f) for f in (23, 26, 39)], ["folha 23", "folha 26", "folha 39"], 22, 18))], A("certo-folhas-repetidas.png"))
C = {3: (52, 88, 132, 128), 97: (56, 0, 136, 30)}
folha("Os dois carimbos da biblioteca", "Páginas 3 e 97 do PDF (a 97 é a 101 do livro), ampliadas.",
      [(O, "o da 3 encosta no fim de III VOLUME; o da 97 já passa por cima do fim de CULTURA e do número 101", AZUL, lado([ori(n, C[n], 150) for n in C], ["p. 3", "p. 97"], 22, 18)),
       (E, "igual ao scan: o corte não levou nenhum pedaço do livro", LARANJA, lado([moldura(corte(L.ed(n, 150), C[n], 150)) for n in C], ["p. 3", "p. 97"], 22, 18))], A("certo-carimbos.png"))
# do scan: pedacos {pagina: (x0, y0) mm do PDF}, 62 x 30 mm
G = {140: (18, 16), 84: (18, 91), 131: (72, 72), 137: (14, 14)}; m = lambda n: (G[n][0], G[n][1], G[n][0] + 62, G[n][1] + 30)
folha("Do scan — defeitos do xerox, que a edição não piorou", "Páginas 140, 84, 131 e 137 do PDF, ampliadas.",
      [(O, "letras falhadas (140, 84 e 131) e uma ruga do papel que entorta algumas letras (137)", AZUL, lado([ori(n, m(n), 130) for n in G], list(map(leg, G)), 20, 18)),
       (E, "igual ao scan: nenhuma letra sumiu nem fechou por causa da edição", LARANJA, lado([moldura(corte(L.ed(n, 130), m(n), 130)) for n in G], list(map(leg, G)), 20, 18))], A("do-scan-xerox.png"))
# diferencas menores
def comreta(n, y, x0, x1): return moldura(corte(reta(L.ed(n, 130), y, x0, x1, 130), JAN[n], 130))
JAN = {123: (6, 1, 136, 22), 197: (6, 84, 136, 108)}
folha("Diferença menor — duas páginas com as linhas um pouco inclinadas", "Páginas 123 e 197 do PDF, ampliadas. A linha vermelha é reta: compare com ela a linha impressa que está junto.",
      [(O, "na 123 as linhas já sobem para a direita; na 197, muito pouco", AZUL, lado([ori(n, JAN[n], 130) for n in JAN], ["p. 123", "p. 197 (a página da gráfica)"], 20, 18)),
       (E, "a 123 só foi endireitada pela metade, e a 197 ficou um pouco mais inclinada que no scan", LARANJA, lado([comreta(123, 12.2, 34, 120), comreta(197, 87.2, 30, 102)], ["p. 123", "p. 197 (a página da gráfica)"], 20, 18))], A("menor-linhas-inclinadas.png"))
# a letra por igual mais escura (engrossou.py: 106 = 1,23 do scan, girada; 107 = 1,11, sem giro)
G2 = {106: (20, 24), 107: (15, 24)}; m2 = lambda n: (G2[n][0], G2[n][1], G2[n][0] + 78, G2[n][1] + 34)
folha("Diferença menor — a letra saiu um pouco mais escura que no scan", "Páginas 106 e 107 do PDF, de frente uma para a outra, ampliadas.",
      [(O, "a letra das duas páginas é quase igual", AZUL, lado([ori(n, m2(n), 220) for n in G2], ["p. 106", "p. 107"], 20, 18)),
       (E, "a 107 saiu um pouco mais escura, e a 106, que o programa endireitou, mais ainda. Dá para ler tudo", LARANJA, lado([moldura(corte(L.ed(n, 220), m2(n), 220)) for n in G2], ["p. 106", "p. 107"], 20, 18))], A("menor-letra-mais-escura.png"))
