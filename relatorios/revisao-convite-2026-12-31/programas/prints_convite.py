"""Os prints de "Convite à filosofia", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py. As medidas escritas nas imagens vem do lugar_papel.csv
(lugar_no_papel.py), do quem.csv (quem_manda_no_tamanho.py) e do engrossou.py. Setas, circulos e riscos ficam no branco: nada impresso e
coberto. Uso: python prints_convite.py <rascunho com o.pdf, e.pdf e lugar_papel.csv> <saida>
"""
import csv, os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, corte, elipse, folha, fonte, lado, moldura, render
from cortadas_a_mao import sumido
from lado_a_lado import LINHA, metade, onde
from o_que_sumiu import cinza, encaixe
pasta, saida = sys.argv[1:3]; os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
LUG = {int(r["p"]): [float(r[k]) for k in ("esq", "dir", "alto", "pe")] for r in csv.DictReader(open(pasta + "/lugar_papel.csv"))}
LUG[6][1] = 138.8   # o lugar_no_papel.py nao conta os numeros do indice; medido na pagina, sem os riscos de caneta
W, H, d = 151.8, 208.7, 72


def frente(a, b):
    """O livro aberto: a par a esquerda, a impar a direita, presas pelo alto."""
    a, b = moldura(a), moldura(b); t = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), "white")
    t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0)); return t


def aberta(f, dpi, linha=False, circulos=()):
    im = render(L.o[f - 1], dpi)
    for c in circulos: elipse(im, c, dpi, 3)
    if linha: x = int(LINHA[f - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
    return moldura(im)


def desce(im, y, dpi, x0=3):
    """Seta em pe, na beirada branca, do alto da folha ate a altura y (mm) da primeira linha; a medida ao lado do meio."""
    k = dpi / 25.4; g = ImageDraw.Draw(im); x = int(x0 * k) + 6; b = int(y * k); g.line([(x, 2), (x, b)], fill=VERM, width=3)
    for z in (2, b): g.line([(x - 5, z), (x + 5, z)], fill=VERM, width=3)
    g.text((x + 9, b // 2 - 10), f"{y / 10:.1f} cm".replace(".", ","), fill=VERM, font=fonte(16)); return im


def lados(p, y=9):
    """Pagina p do PDF com duas setas deitadas, do lado do papel ate o texto, na altura y (mm), onde nao ha nada impresso."""
    im = L.ed(p, d); k = d / 25.4; g = ImageDraw.Draw(im); f = fonte(15); y = int(y * k)
    for a, b in ((0, LUG[p][0]), (LUG[p][1], W)):
        A1, B1 = int(a * k) + 2, int(b * k) - 3; g.line([(A1, y), (B1, y)], fill=VERM, width=3)
        for z in (A1, B1): g.line([(z, y - 5), (z, y + 5)], fill=VERM, width=3)
        t = f"{(b - a) / 10:.1f} cm".replace(".", ","); g.text((min(im.width - f.getlength(t) - 3, max(3, (A1 + B1 - f.getlength(t)) / 2)), y + 6), t, fill=VERM, font=f)
    return im


leg = lambda ps: [f"p. {p} e {p + 1}" for p in ps]; fl = lambda p: onde(p)[0]; pgs = lambda ps: ", ".join(leg(ps)).replace("p. ", "")
ab = lambda ps, **k: lado([aberta(fl(p), d, **k) for p in ps], leg(ps), 22, 18)
fr = lambda ps, **k: lado([frente(lados(p, **k), lados(p + 1, **k)) for p in ps], leg(ps), 22, 18)
REF = (88, 31)   # paginas no lugar do meio do livro, para comparar
# 1 cortadas a mao
folha("Erro 1 — cortadas à mão, com o texto fora do lugar para a direita", "Páginas 10 e 11 do PDF. A cortada à mão com o texto fora do lugar é a 10. As setas medem o branco dos dois lados do texto.",
      [(O, "a foto pegou, à esquerda, uma tira que não é da página: o texto está longe da beirada da foto", AZUL, lado([aberta(fl(10), d)], leg((10,)), 22, 18)),
       (E, "o programa contou essa tira como se fosse papel do livro: sobrou 3,7 cm de um lado e 1,1 do outro", LARANJA, fr((10,)))], A("erro-1-a-mao-p10.png"))
folha("Erro 1 — cortadas à mão, com o texto fora do lugar para a direita", "Páginas 6 e 210 do PDF. Ao lado, a 208, no lugar certo, para comparar.",
      [(O, "as folhas inteiras do scan: a página de que se fala é a da esquerda", AZUL, lado([aberta(fl(p), d) for p in (6, 210)], ["p. 6 (e 7)", "p. 210 (a última)"], 22, 18)),
       (E, "na 6, o texto está 8 milímetros para a direita do lugar das outras; na 210, 11 milímetros", LARANJA, lado([moldura(lados(p)) for p in (6, 210, 208)], ["p. 6", "p. 210", "p. 208 (certa)"], 22, 18))], A("erro-1-a-mao-p6-e-210.png"))
# 2 fora da dobra. DOBRA = lugar da dobra na largura da folha (dobra_entre_textos.py) e as alturas, em mm, onde ha risquinho dela
DOBRA = {160: (.483, 1, 70), 192: (.500, 28, 182), 128: (.504, 22, 146), 32: (.513, 22, 188), 50: (.510, 22, 106), 16: (.507, 22, 172)}
def com_dobra(p):
    f = fl(p); x = DOBRA[p][0] * L.o[f - 1].rect.width * 25.4 / 72; return aberta(f, d, True, [(x - 3.2, DOBRA[p][1], x + 3.2, DOBRA[p][2])])
for i, (ps, ed, frase) in enumerate((((160, 192), (161, 193, REF[1]), "o texto da 161 foi 9 milímetros para a esquerda, e o da 193, 7. À direita, uma página certa para comparar"),
                                     ((128, 32), (128, REF[0], 33, REF[1]), "o texto da 128 foi 7 milímetros para a direita, e o da 33, 7 para a esquerda. Ao lado de cada uma, uma página certa"),
                                     ((50, 16), (51, 17, REF[1]), "o texto da 51 e o da 17 foram 5 milímetros para a esquerda. À direita, uma página certa para comparar")), 1):
    folha("Erro 2 — texto para o lado, porque a folha foi dividida fora da dobra", f"Páginas {', '.join(str(n) for n in ed if n not in REF)} do PDF. As setas medem o branco dos dois lados do texto.".replace(", ", " e ", 1),
          [(O, "a linha vermelha é onde o programa dividiu. No oval, os risquinhos da dobra, que ficam 7 a 8 milímetros ao lado", AZUL, lado([com_dobra(p) for p in ps], leg(ps), 22, 18)),
           (E, frase, LARANJA, lado([moldura(lados(p)) for p in ed], [f"p. {p}" + (" (certa)" if p in REF else "") for p in ed], 22, 18))], A(f"erro-2-fora-da-dobra-{i}.png"))
# 3 torta
folha("Erro 3 — as duas páginas de uma folha torta saíram desencontradas", "Páginas 184 e 185 do PDF. A seta em pé vai do alto da folha até o cabeçalho.",
      [(O, "a folha está torta no scan, cerca de 3 graus", AZUL, lado([aberta(fl(184), 85)], leg((184,)), 22, 18)),
       (E, "as duas saíram retas, mas a 184 ficou 8 milímetros mais alta que a 185, e o texto da 185 foi 8 milímetros para a direita", LARANJA,
        lado([frente(desce(lados(184, 196), LUG[184][2], d), desce(lados(185, 196), LUG[185][2], d))], leg((184,)), 22, 18))], A("erro-3-folha-torta.png"))


def ori(n, m, dp):
    """O mesmo pedaco no scan, pelo encaixe do o_que_sumiu.py."""
    f, l = onde(n); r = metade(L.o[f - 1], l); M, _ = encaixe(cinza(L.e[n - 1]), cinza(L.o[f - 1], r)); k = 150 / 25.4
    c = np.array([[m[0], m[2], m[0], m[2]], [m[1], m[1], m[3], m[3]], [1 / k] * 4]) * k; q = (M @ c) / k; x0, y0 = q.min(1); im = L.orig(n, dp); K = dp / 25.4
    t = Image.new("RGB", (int((m[2] - m[0]) * K), int((m[3] - m[1]) * K)), "white"); t.paste(im, (-int(x0 * K), -int(y0 * K))); return moldura(t)


def barra(im, y0, y1, dp, x=2.5):
    """Risco em pe no branco da esquerda, ao lado das linhas de y0 a y1 (mm do pedaco)."""
    k = dp / 25.4; ImageDraw.Draw(im).line([(int(x * k), int(y0 * k)), (int(x * k), int(y1 * k))], fill=VERM, width=7); return im


# 4 letra mais grossa em faixas (alturas das linhas grossas: engrossou.py)
for n, x, y, gr, arq in ((22, 13, 27.5, ((36, 44),), "1"), (172, 13, 27.5, ((32, 40), (52, 60)), "2")):
    dp = 230; z = (x, y, x + 78, y + 36)
    folha("Erro 4 — algumas linhas saíram com a letra mais grossa", f"Página {n} do PDF, a {n + 4} do livro, ampliada. O risco vermelho mostra as linhas mais grossas.",
          [(O, "no scan, todas as linhas têm a mesma grossura", AZUL, ori(n, z, dp)),
           (E, "no PDF, duas ou três linhas seguidas ficam mais escuras, e isso se repete página abaixo", LARANJA,
            (lambda im: [barra(im, a - y, b - y, dp) for a, b in gr][-1])(moldura(corte(L.ed(n, dp), z, dp))))], A(f"erro-4-letra-grossa-{arq}.png"))
# 5 riscos
C = {7: ((14, 33, 23, 126),), 11: ((16.5, 16, 24.5, 34),)}
def com(n):
    im = L.ed(n, d)
    for c in C[n]: elipse(im, c, d, 3)
    return moldura(im)
folha("Erro 5 — sobraram risquinhos da dobra em duas páginas", "Páginas 7 e 11 do PDF.",
      [(O, "o risco preto em pé é a sombra da dobra do livro", AZUL, lado([aberta(fl(6), d), aberta(fl(10), d)], ["p. 6 e 7", "p. 10 e 11"], 22, 18)),
       (E, "o programa tirou quase todo o risco. No círculo, os pedacinhos que ficaram", LARANJA, lado([com(7), com(11)], ["p. 7", "p. 11"], 22, 18))], A("erro-5-riscos-da-dobra.png"))
# 6 tamanho
def menor(p, w=139.6, h=190.2):
    k = d / 25.4; im = L.ed(p, d); x = (LUG[p][0] + LUG[p][1]) / 2 - w / 2; x = min(max(x, 0.8), W - w - .8); y = min(LUG[p][2] - (h - (LUG[p][3] - LUG[p][2])) / 2, H - h - 1)
    ImageDraw.Draw(im).rectangle([int(x * k), int(y * k), int((x + w) * k), int((y + h) * k)], outline=VERM, width=2); return im
folha("Erro 6 — a folha do livro ficou maior por causa de três páginas em branco", "Páginas 64, 92 e 94 do PDF, em branco, e as que ficam de frente para elas.",
      [(O, "as três estão em branco no scan: não há o que cortar, e o programa ficou com a metade inteira da foto", AZUL, lado([aberta(fl(p), 56) for p in (64, 92, 94)], leg((64, 92, 94)), 18, 18)),
       (E, "o livro todo saiu com 15,2 por 20,9 cm. Sem as três, seria 14,0 por 19,0: o quadro vermelho", LARANJA, lado([frente(L.ed(p, d), menor(p + 1)) for p in (64, 94)], leg((64, 94)), 22, 18))], A("erro-6-folha-maior.png"))
# certo
def saiu(n):
    s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(H / 25.4 * d); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
ps = (6, 9, 10, 11, 210); lg = [f"p. {n}" for n in ps]
folha("Certo — as cinco páginas cortadas à mão não perderam texto", "Páginas 6, 9, 10, 11 e 210 do PDF.",
      [(O, "em vermelho, o que não foi para o PDF: o risco da dobra, pedaço da página vizinha, sujeira e, na 6, pontas dos riscos de caneta do leitor", AZUL, lado([saiu(n) for n in ps], lg, 18, 18)),
       (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, d)) for n in ps], lg, 18, 18))], A("certo-cortadas-a-mao.png"))
ps = (57, 58, 82, 83, 84, 85, 94, 95)
folha("Certo — as quatro folhas repetidas que foram tiradas", "Folhas 57 e 58, 82 a 85, 94 e 95 do scan. São as fotos inteiras: a que ficou e a que foi tirada.",
      [(O, "a 58 repete a 57; as duas estão boas", AZUL, lado([aberta(f, d) for f in (57, 58)], ["folha 57 (ficou)", "folha 58 (tirada)"], 22, 18)),
       (O, "a 94 repete a 95 e tem a borda preta; a 95 está mais limpa", AZUL, lado([aberta(f, d) for f in (95, 94)], ["folha 95 (ficou)", "folha 94 (tirada)"], 22, 18)),
       (O, "a 83 saiu dobrada e a 85 é igual à 84", AZUL, lado([aberta(f, 58) for f in (84, 83, 85)], ["folha 84 (ficou)", "folha 83 (tirada)", "folha 85 (tirada)"], 22, 18))], A("certo-folhas-repetidas.png"))
folha("Certo — o carimbo da p. 97 e a escrita da p. 4", "Páginas 4 e 97 do PDF.",
      [(O, "os carimbos e a escrita da biblioteca", AZUL, lado([moldura(L.orig(n, d)) for n in (4, 97)], ["p. 4", "p. 97"], 22, 18)),
       (E, "continuam no PDF e não cobrem nenhuma letra", LARANJA, lado([moldura(L.ed(n, d)) for n in (4, 97)], ["p. 4", "p. 97"], 22, 18))], A("certo-carimbo-e-escrita.png"))
# do scan: pedacos {pagina: (x0, y0) mm do PDF}, 72 x 34 mm
G = {50: (18, 86), 61: (24, 168), 9: (18, 60), 76: (16, 162)}; m = lambda n: (G[n][0], G[n][1], G[n][0] + 72, G[n][1] + 34)
folha("Do scan — defeitos do xerox, que a edição não piorou", "Páginas 50, 61, 9 e 76 do PDF, ampliadas.",
      [(O, "linhas quebradas no meio (50), nota do pé quase apagada (61), começo das linhas falhado (9), últimas linhas falhadas (76)", AZUL, lado([ori(n, m(n), 120) for n in G], [f"p. {n}" for n in G], 20, 18)),
       (E, "igual ao scan", LARANJA, lado([moldura(corte(L.ed(n, 120), m(n), 120)) for n in G], [f"p. {n}" for n in G], 20, 18))], A("do-scan-xerox.png"))
