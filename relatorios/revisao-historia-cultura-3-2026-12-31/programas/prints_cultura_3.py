"""Os prints de "Filosofia e história da cultura - Volume II", no modelo do girar: faixa azul = original, faixa laranja = editado, o que
olhar em vermelho. So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py. As alturas escritas nas imagens sao
medidas aqui, na hora, por alto_das_aberturas.py (primeira linha impressa; no scan, a partir do alto do papel). Setas e circulos ficam no
branco: nada impresso e coberto. Uso: python prints_cultura_2.py <rascunho com o.pdf e e.pdf> <saida>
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
DEZ = (9, 23, 33, 37, 67, 109, 119, 139, 165, 183)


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
def reta(im, y, x0, x1, dpi):
    """Linha deitada, bem reta, logo abaixo de um titulo (y em mm, no branco)."""
    k = dpi / 25.4; ImageDraw.Draw(im).line([(int(x0 * k), int(y * k)), (int(x1 * k), int(y * k))], fill=VERM, width=3); return im


# 1 folha de rosto torta
A3 = lambda im, y, x0, x1: moldura(reta(im, y, x0, x1, 100))
folha("Erro 1 — a folha de rosto saiu torta", "Página 3 do PDF. A linha vermelha é reta: compare com ela o título que está em cima.",
      [(O, "o título está reto: a distância até a linha é igual dos dois lados", AZUL, lado([moldura(reta(L.orig(3, 100), 93, 34, 150, 100))], ["p. 3"], 20, 18)),
       (E, "o título desce para a direita: a linha fica longe do H e perto do último A", LARANJA, lado([moldura(reta(L.ed(3, 100), 87.4, 8, 124, 100))], ["p. 3"], 20, 18))], A("erro-1-folha-de-rosto-torta.png"))
# 2 a 97 baixa
def aberto_ed(n, dpi=d):
    """O livro aberto no PDF, com a seta do alto da folha ate o cabecalho e a da ultima linha ate o pe, nas duas paginas."""
    im = par_dif(L, n, dpi); k = dpi / 25.4; w = L.e[n - 1].rect.width * 25.4 / 72 + 10 / k
    for m, x in ((n, 8), (n + 1, w + 6)): seta(im, x, 0, alto(L.e[m - 1]), dpi); seta(im, x, PE[m], 202.2, dpi)
    return im
PE = {96: 182.9, 97: 196.6, 98: 182.9, 99: 182.9}
import csv
PE.update({int(r["p"]): float(r["pe"]) for r in csv.DictReader(open(pasta + "/lugar_papel.csv")) if int(r["p"]) in PE})
folha("Erro 2 — a página 97 ficou mais baixa que a da frente", "Páginas 96 e 97 do PDF, abertas. Ao lado, as páginas 98 e 99, que estão certas.",
      [(O, "no scan, o texto das duas páginas começa quase na mesma altura", AZUL, lado([moldura(render(L.o[onde(n)[0] - 1], 62)) for n in (96, 98)], ["p. 96 e 97", "p. 98 e 99"], 22, 18)),
       (E, "por causa do carimbo, a 97 ficou 1,2 centímetro mais baixa que a 96, e a última linha, a 6 milímetros da beirada", LARANJA, lado([aberto_ed(n) for n in (96, 98)], ["p. 96 e 97", "p. 98 e 99 (certas)"], 22, 18))], A("erro-2-pagina-97-mais-baixa.png"))
# 3 comecos de capitulo
folha("Erro 3 — dez começos de capítulo saíram mais altos do que no livro", "Páginas 23 e 139 do PDF. Ao lado, a 53, que ficou no lugar certo. A seta vai do alto da folha até o título.",
      [(O, "no scan, o título dos três capítulos fica quase na mesma altura do papel", AZUL, lado([scan_seta(n, 58) for n in (23, 139, 53)], ["p. 23", "p. 139", "p. 53 (certa)"], 22, 18)),
       (E, "a página inteira subiu: o título da 23 e o da 139 ficaram perto de 6 milímetros mais altos que o da 53", LARANJA, lado([ed_seta(n) for n in (23, 139, 53)], ["p. 23", "p. 139", "p. 53 (certa)"], 22, 18))], A("erro-3-aberturas-mais-altas.png"))
folha("Erro 3 — as dez páginas em que isso acontece", "Páginas 9, 23, 33, 37, 67, 109, 119, 139, 165 e 183 do PDF, e duas certas, a 85 e a 173, para comparar.",
      [(E, "as seis primeiras: o título está a 3,7 ou 3,8 centímetros do alto", LARANJA, lado([ed_seta(n, 48) for n in DEZ[:6]], list(map(leg, DEZ[:6])), 16, 18)),
       (E, "as outras quatro. Na 85 e na 173, cortadas à mão, o título ficou a 4,4 e a 4,3 centímetros", LARANJA, lado([ed_seta(n, 48) for n in DEZ[6:] + (85, 173)], list(map(leg, DEZ[6:])) + ["p. 85 (certa)", "p. 173 (certa)"], 16, 18))], A("erro-3-as-dez.png"))
# certo
def saiu(n, dpi=d):
    s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(202.2 / 25.4 * dpi); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
ps = (5, 48, 101, 161, 179)
folha("Certo — as páginas cortadas à mão não perderam texto", "Cinco das 52: as páginas 5, 48, 101, 161 e 179 do PDF.",
      [(O, "em vermelho, o que não foi para o PDF: a sombra da dobra e das beiradas, e pedaço da página vizinha", AZUL, lado([saiu(n) for n in ps], list(map(leg, ps)), 18, 18)),
       (E, "os títulos, os números, a lista de livros e as notas do pé saíram inteiros", LARANJA, lado([moldura(L.ed(n, d)) for n in ps], list(map(leg, ps)), 18, 18))], A("certo-cortadas-a-mao.png"))
def metade_de(f, l, dpi=66): return moldura(render(L.o[f - 1], dpi, metade(L.o[f - 1], l)))
aberta = lambda f, dpi=66: moldura(render(L.o[f - 1], dpi))
folha("Certo — as folhas repetidas do scan", "Folhas 86 e 87, e 94 e 95 do scan: em cima o que saiu, embaixo o que ficou.",
      [("TIRADAS", "a 86 é igual à 87. Da 94 e da 95 saiu a metade copiada com o papel dobrado, que tem letras tortas", AZUL, lado([aberta(86), metade_de(94, "esq"), metade_de(95, "dir")], ["folha 86", "folha 94, esquerda", "folha 95, direita"], 22, 18)),
       ("FICARAM", "todas inteiras, na ordem certa: páginas 170 e 171, 184 e 185 do PDF", LARANJA, lado([aberta(87), metade_de(95, "esq"), metade_de(94, "dir")], ["folha 87", "folha 95, esquerda", "folha 94, direita"], 22, 18))], A("certo-folhas-repetidas.png"))
folha("Certo — os dois carimbos da biblioteca não cobrem texto", "Páginas 3 e 97 do PDF (a 97 é a 101 do livro).",
      [(O, "o da 3 encosta no fim de II VOLUME; o da 97 fica em cima do número 101", AZUL, lado([moldura(L.orig(n, d)) for n in (3, 97)], ["p. 3", "p. 97"], 22, 18)),
       (E, "os dois carimbos continuam no PDF, e nenhuma letra do livro se perdeu", LARANJA, lado([moldura(L.ed(n, d)) for n in (3, 97)], ["p. 3", "p. 97"], 22, 18))], A("certo-carimbos.png"))
# do scan: pedacos {pagina: (x0, y0) mm do PDF}, 66 x 34 mm
G = {11: (38, 82), 195: (56, 52), 65: (16, 158), 64: (24, 158)}; m = lambda n: (G[n][0], G[n][1], G[n][0] + 66, G[n][1] + 34)
folha("Do scan — defeitos do xerox, que a edição não piorou", "Páginas 11, 195, 65 e 64 do PDF, ampliadas.",
      [(O, "papel copiado dobrado (11 e 195): letras tortas ou escondidas; nota do pé fraca (65 e 64)", AZUL, lado([ori(n, m(n), 130) for n in G], list(map(leg, G)), 20, 18)),
       (E, "igual ao scan, com a letra só um pouco mais escura, o que até ajuda a ler as notas", LARANJA, lado([moldura(corte(L.ed(n, 130), m(n), 130)) for n in G], list(map(leg, G)), 20, 18))], A("do-scan-xerox.png"))
# diferenca menor: a letra por igual mais escura (engrossou.py: 140 = 1,24 do scan, girada; 141 = 1,10, sem giro)
G2 = {140: (24, 24), 141: (12, 24)}; m2 = lambda n: (G2[n][0], G2[n][1], G2[n][0] + 78, G2[n][1] + 34)
folha("Diferença menor — a letra saiu um pouco mais escura que no scan", "Páginas 140 e 141 do PDF, de frente uma para a outra, ampliadas.",
      [(O, "a letra das duas páginas é quase igual", AZUL, lado([ori(n, m2(n), 220) for n in G2], ["p. 140", "p. 141"], 20, 18)),
       (E, "a 141 saiu um pouco mais escura, e a 140, que o programa endireitou, mais ainda. Dá para ler tudo", LARANJA, lado([moldura(corte(L.ed(n, 220), m2(n), 220)) for n in G2], ["p. 140", "p. 141"], 20, 18))], A("menor-letra-mais-escura.png"))
