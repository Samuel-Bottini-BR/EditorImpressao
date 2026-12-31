"""Os prints de "Filosofia e história da cultura - Volume I", no modelo do girar: faixa azul = original, faixa laranja = editado, o que
olhar em vermelho. So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py. As alturas escritas nas imagens sao
medidas aqui, na hora, por alto_das_aberturas.py (primeira linha impressa; no scan, a partir do alto do papel). Setas e circulos ficam no
branco: nada impresso e coberto. Uso: python prints_cultura_1.py <rascunho com o.pdf e e.pdf> <saida>
"""
import os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alto_das_aberturas import papel, primeira
from cortadas_a_mao import sumido
from desenho_dos_prints import AZUL, LARANJA, O, E, VERM, Livro, corte, elipse, folha, fonte, lado, moldura, par_dif, render
from lado_a_lado import LINHA, livro, metade, onde
from o_que_sumiu import cinza, encaixe
pasta, saida = sys.argv[1:3]; os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n); d = 72
OITO = (9, 31, 47, 71, 107, 127, 149, 177)


def seta(im, x, y0, y1, dpi, txt=None):
    """Seta em pe em x, de y0 a y1 (mm), com a medida a direita, no alto do trecho."""
    k = dpi / 25.4; g = ImageDraw.Draw(im); x = int(x * k); a, b = int(y0 * k) + 2, int(y1 * k); g.line([(x, a), (x, b)], fill=VERM, width=3)
    for z in (a, b): g.line([(x - 6, z), (x + 6, z)], fill=VERM, width=3)
    g.text((x + 9, (a + b) // 2 - 10), txt or f"{(y1 - y0) / 10:.1f} cm".replace(".", ","), fill=VERM, font=fonte(16)); return im


def deitada(im, y, x0, x1, dpi, txt):
    k = dpi / 25.4; g = ImageDraw.Draw(im); y = int(y * k); a, b = int(x0 * k) + 2, int(x1 * k) - 3; g.line([(a, y), (b, y)], fill=VERM, width=3)
    for z in (a, b): g.line([(z, y - 6), (z, y + 6)], fill=VERM, width=3)
    f = fonte(16); g.text(((a + b - f.getlength(txt)) / 2, y + 7), txt, fill=VERM, font=f); return im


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
# 1 aberturas que subiram
folha("Erro 1 — oito começos de capítulo saíram mais altos do que no livro", "Páginas 31 e 127 do PDF. Ao lado, a 17, que ficou no lugar certo. A seta vai do alto da folha até o título.",
      [(O, "no scan, o título dos três capítulos fica quase na mesma altura do papel", AZUL, lado([scan_seta(n, 58) for n in (31, 127, 17)], ["p. 31", "p. 127", "p. 17 (certa)"], 22, 18)),
       (E, "na 31 e na 127 a página inteira subiu 1,2 a 1,3 centímetro, e sobrou mais branco embaixo", LARANJA, lado([ed_seta(n) for n in (31, 127, 17)], ["p. 31", "p. 127", "p. 17 (certa)"], 22, 18))], A("erro-1-aberturas-mais-altas.png"))
folha("Erro 1 — as oito páginas em que isso acontece", "Páginas 9, 31, 47, 71, 107, 127, 149 e 177 do PDF, e duas certas, a 11 e a 189, para comparar.",
      [(E, "as quatro primeiras: o título está a 2,9 centímetros do alto", LARANJA, lado([ed_seta(n, 50) for n in OITO[:4]], list(map(leg, OITO[:4])), 20, 18)),
       (E, "as outras quatro, também a 2,9. Na 11 e na 189, cortadas à mão, o título ficou a 4,5 e a 4,2 centímetros", LARANJA, lado([ed_seta(n, 50) for n in OITO[4:] + (11, 189)], list(map(leg, OITO[4:])) + ["p. 11 (certa)", "p. 189 (certa)"], 20, 18))], A("erro-1-as-oito.png"))
# 2 em branco menores
def aberto_medido(n, dpi=d):
    """O livro aberto, as duas presas na dobra pelo alto; a largura escrita na parte branca de cada uma."""
    k = dpi / 25.4; im = par_dif(L, n, dpi); a, b = (L.e[i - 1].rect.width * 25.4 / 72 for i in (n, n + 1)); y = 12
    deitada(im, y, 0, a, dpi, f"{a / 10:.1f} cm".replace(".", ",")); deitada(im, y, a + 10 / k, a + 10 / k + b, dpi, f"{b / 10:.1f} cm".replace(".", ",")); return im
folha("Erro 2 — nove páginas em branco saíram menores que as outras", "Páginas 30, 70 e 46 do PDF, em branco, com a página de frente. As setas medem a largura de cada uma.",
      [(O, "no scan, as três folhas são do mesmo tamanho", AZUL, lado([moldura(render(L.o[onde(n)[0] - 1], 58)) for n in (30, 70, 46)], ["p. 30 e 31", "p. 70 e 71", "p. 46 e 47"], 22, 18)),
       (E, "a 30 e a 70 saíram 1,5 centímetro mais estreitas e 3 milímetros mais baixas. A 46 saiu certa", LARANJA, lado([aberto_medido(n, 58) for n in (30, 70, 46)], ["p. 30 e 31", "p. 70 e 71", "p. 46 e 47 (certa)"], 22, 18))], A("erro-2-em-branco-menores.png"))
# certo
def saiu(n, dpi=d):
    s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(194.4 / 25.4 * dpi); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
ps = (7, 45, 84, 113, 188)
folha("Certo — as páginas cortadas à mão não perderam texto", "Cinco das 37: as páginas 7, 45, 84, 113 e 188 do PDF.",
      [(O, "em vermelho, o que não foi para o PDF: a sombra da dobra e das beiradas, e pedaço da página vizinha", AZUL, lado([saiu(n) for n in ps], list(map(leg, ps)), 18, 18)),
       (E, "os textos, os números do índice, o quadro e a nota do pé saíram inteiros", LARANJA, lado([moldura(L.ed(n, d)) for n in ps], list(map(leg, ps)), 18, 18))], A("certo-cortadas-a-mao.png"))
aberta = lambda f, dpi=58: moldura(render(L.o[f - 1], dpi))
folha("Certo — as três folhas repetidas que foram tiradas", "Folhas 7 e 8, 25 e 26, 76 e 77 do scan: em cima a tirada, embaixo a que ficou.",
      [("TIRADAS", "a 7 é igual à 8; a 25 e a 76 foram copiadas com o papel dobrado", AZUL, lado([aberta(f) for f in (7, 25, 76)], ["folha 7", "folha 25", "folha 76"], 22, 18)),
       ("FICARAM", "as três estão inteiras e são as melhores fotos", LARANJA, lado([aberta(f) for f in (8, 26, 77)], ["folha 8", "folha 26", "folha 77"], 22, 18))], A("certo-folhas-repetidas.png"))
folha("Certo — os dois carimbos da biblioteca", "Páginas 3 e 97 do PDF (a 97 é a 101 do livro).",
      [(O, "os carimbos não cobrem nenhuma letra", AZUL, lado([moldura(L.orig(n, d)) for n in (3, 97)], ["p. 3", "p. 97"], 22, 18)),
       (E, "o da 3 continua no PDF. O da 97 ficou de fora, e o número 101 e o cabeçalho saíram inteiros", LARANJA, lado([moldura(L.ed(n, d)) for n in (3, 97)], ["p. 3", "p. 97"], 22, 18))], A("certo-carimbos.png"))
# do scan: pedacos {pagina: (x0, y0) mm do PDF}, 62 x 30 mm
G = {113: (38, 74), 29: (13, 20), 109: (13, 132), 142: (73, 160), 202: (24, 160)}; m = lambda n: (G[n][0], G[n][1], G[n][0] + 62, G[n][1] + 30)
folha("Do scan — defeitos do xerox, que a edição não piorou", "Páginas 113, 29, 109, 142 e 202 do PDF, ampliadas.",
      [(O, "letras esticadas pela dobra do papel (113), começo das linhas fraco (29 e 109), última linha fraca (142 e 202)", AZUL, lado([ori(n, m(n), 120) for n in G], list(map(leg, G)), 20, 18)),
       (E, "igual ao scan, com a letra só um pouco mais escura", LARANJA, lado([moldura(corte(L.ed(n, 120), m(n), 120)) for n in G], list(map(leg, G)), 20, 18))], A("do-scan-xerox.png"))
# diferenca menor: a letra por igual mais escura (engrossou.py: 172 = 1,09 do scan, sem giro; 173 = 1,22, girada)
G2 = {172: (24, 24), 173: (12, 24)}; m2 = lambda n: (G2[n][0], G2[n][1], G2[n][0] + 78, G2[n][1] + 34)
folha("Diferença menor — a letra saiu um pouco mais escura que no scan", "Páginas 172 e 173 do PDF, de frente uma para a outra, ampliadas.",
      [(O, "a letra das duas páginas é quase igual", AZUL, lado([ori(n, m2(n), 220) for n in G2], ["p. 172", "p. 173"], 20, 18)),
       (E, "a 172 saiu um pouco mais escura, e a 173, que o programa endireitou, mais ainda. Dá para ler tudo", LARANJA, lado([moldura(corte(L.ed(n, 220), m2(n), 220)) for n in G2], ["p. 172", "p. 173"], 20, 18))], A("menor-letra-mais-escura.png"))
