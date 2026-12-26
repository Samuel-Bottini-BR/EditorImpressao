"""Os prints de "O problema social", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py (vieram do revisor da Noologia geral).
Uso: python prints_problema_social.py <pasta com o.pdf e e.pdf> <saida>
"""
import os, sys
import numpy as np
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import onde
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, aberto, corte, cota, folha, fonte, lado, moldura, par, par_dif


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    # 1. brancas menores: um par certo (130-131) e os dois errados
    dpi = 50; ns = (130, 26, 156); eds = []
    for n in ns:
        im = par_dif(L, n, dpi)
        if n != 130:
            w, h = L.ed(n, dpi).size; ImageDraw.Draw(im).rectangle([1, 1, w + 2, h + 2], outline=VERM, width=5)
        eds.append(im)
    folha("Erro 1 — duas páginas em branco menores que as outras", "São a 26 e a 156. Cada desenho é o livro aberto em duas páginas.",
          [(O, "no papel, a página em branco tem o tamanho da página da frente", AZUL,
            lado([aberto(L, n, dpi) for n in ns], [f"folha {onde(n)[0]} do scan" for n in ns], 40)),
           (E, "a p. 130 saiu certa; a 26 e a 156 (vermelho) saíram meio centímetro mais estreitas e 3,7 cm mais baixas", LARANJA,
            lado(eds, ["p. 130 e 131: certo", "p. 26 e 27: a 26 é menor", "p. 156 e 157: a 156 é menor"], 40))], A("erro-1-brancas-menores.png"))
    # 2. tres das 40 cortadas a mao
    dpi = 75; ns = (155, 197, 207); leg = ["p. 155 (no livro, 159)", "p. 197 (no livro, 201)", "p. 207 (no livro, 211)"]
    folha("Certo — as páginas cortadas à mão", "Três das 40 que quem editou cortou à mão: uma curta, uma de abertura e uma com quadro.",
          [(O, "a sombra preta e os riscos nas beiradas são da máquina de xerox", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 36)),
           (E, "a sujeira saiu; o texto, o cabeçalho e o número ficaram inteiros", LARANJA, lado([moldura(L.ed(n, dpi)) for n in ns], leg, 36))],
          A("certo-cortadas-a-mao.png"))
    # 3. o comeco que o scan nao tem
    dpi = 70
    folha("Falta no scan — as páginas 1 a 5 do livro", "As duas primeiras folhas do scan e as quatro primeiras páginas do PDF.",
          [(O, "a primeira folha já é a lista da coleção e a folha de rosto (seriam as páginas 6 e 7); a segunda traz a 8 e a 9", AZUL,
            lado([aberto(L, 2, dpi), aberto(L, 4, dpi)], ["folha 1 do scan", "folha 2 do scan"], 40)),
           (E, "a p. 1, em branco, foi posta por quem editou", LARANJA,
            lado([moldura(L.ed(n, dpi)) for n in (1, 2, 3, 4)], ["p. 1: posta", "p. 2: lista da coleção", "p. 3: folha de rosto", "p. 4 (no livro, 8)"], 30))],
          A("falta-no-scan-comeco.png"))
    # 4. o texto mais para o pe: as linhas e as cotas sao medidas na propria imagem
    n = 142; dpi = 62; k = dpi / 25.4; f = fonte(24); so = aberto(L, n, dpi); p = par(L, n, dpi)
    y = lambda mm: int(mm * k)

    def bloco(im, x0, x1):
        m = (np.asarray(im.convert("L"))[:, int(x0):int(x1)] < 110).mean(1); w = np.where(m > .06)[0]; w = w[w > 25 * k]
        return int(w[0]), int(w[-1])
    a0, a1 = bloco(so, so.width * .18, so.width * .38); b0, b1 = bloco(p, p.width * .18, p.width * .40)
    a1 += 4; b1 += 4   # a seta comeca logo abaixo da ultima linha, sem riscar a letra
    d = ImageDraw.Draw(so); g = ImageDraw.Draw(p); cm = lambda v: f"{v / k / 10:.1f} cm".replace(".", ",")
    for v in (18.3, 213.6): d.line([(0, y(v)), (so.width, y(v))], fill=VERM, width=2)
    x = int(so.width * .147); cota(d, x, y(18.3), a0, cm(a0 - y(18.3)), f); cota(d, x, a1, y(213.6), cm(y(213.6) - a1), fonte(17))
    x = int(p.width * .128); cota(g, x, 0, b0, cm(b0), f); cota(g, x, b1, p.height, cm(p.height - b1), f)
    folha("Para você ver — o texto fica mais para o pé da página", "Páginas 142 e 143 (no livro, 146 e 147). É assim no livro inteiro.",
          [(O, "as linhas vermelhas são o alto e o pé do papel do livro; acima dele há uma faixa branca da máquina de xerox", AZUL, so),
           (E, "o branco de cima ficou bem maior que o do pé", LARANJA, moldura(p))], A("observacao-texto-para-o-pe.png"))
    # 5. duas aberturas com o texto mais longe da dobra: 185 (como as outras), 131 e 197
    dpi = 62; k = dpi / 25.4; ims = []; ns = (185, 131, 197)
    for n in ns:
        im = L.ed(n, dpi); c = np.where((np.asarray(im.convert("L")) < 128).mean(0) > .02)[0]; d = ImageDraw.Draw(im); yy = int(52 * k)
        for x0, x1 in ((0, c[0]), (c[-1], im.width)):
            d.line([(x0, yy), (x1, yy)], fill=VERM, width=4)
            t = f"{(x1 - x0) / k / 10:.1f}".replace(".", ","); xt = max(2, min(im.width - 44, (x0 + x1) // 2 - 18))
            d.text((xt, yy - 38), t, fill=VERM, font=fonte(24), stroke_width=4, stroke_fill="white")
        ims.append(moldura(im))
    folha("Para você ver — duas aberturas com o texto mais longe da dobra",
          "Os números são o branco de cada lado, em centímetros. A dobra do livro fica à esquerda destas páginas.",
          [(O, "as três aberturas no scan", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], [f"p. {n}" for n in ns], 40)),
           (E, "nas p. 131 e 197 o texto ficou meio centímetro mais longe da dobra que na 185 e nas outras", LARANJA,
            lado(ims, ["p. 185: como as outras", "p. 131", "p. 197"], 40))], A("observacao-texto-longe-da-dobra.png"))
    # 6. do scan: letras falhadas (p. 107)
    dpi = 150
    folha("Do scan — letras falhadas", "Página 107 (no livro, 111), um pedaço do meio, de perto. É das piores.",
          [(O, "as letras já estão falhadas no xerox", AZUL, moldura(corte(L.orig(107, dpi), (28, 72, 142, 118), dpi))),
           (E, "saiu quase igual: dá para ler, com esforço", LARANJA, moldura(corte(L.ed(107, dpi), (10, 77, 124, 123), dpi)))],
          A("do-scan-letras-falhadas-p107.png"))
    # 7. do scan: o carimbo e o numero a mao
    dpi = 110
    a = [corte(L.orig(96, dpi), (0, 140, 90, 215), dpi), corte(L.orig(222, dpi), (80, 95, 153, 145), dpi)]
    b = [corte(L.ed(96, dpi), (0, 147, 90, 222), dpi), corte(L.ed(222, dpi), (65, 100, 138, 150), dpi)]
    folha("Do scan — o carimbo da biblioteca e um número escrito à mão",
          "Página 96 (no livro, 100), canto de baixo, e página 222 (no livro, 226), margem da direita.",
          [(O, "os dois já estão no xerox", AZUL, lado([moldura(i) for i in a], ["p. 96", "p. 222"], 40)),
           (E, "ficaram; o carimbo cobre o começo de algumas linhas", LARANJA, lado([moldura(i) for i in b], ["p. 96", "p. 222"], 40))],
          A("do-scan-carimbo-e-numero.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
