"""Os prints de "Psicologia", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py.
Uso: python prints_psicologia.py <pasta com o.pdf, e.pdf e cab.csv (do cabecalho.py)> <saida>
"""
import csv, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, O, E, Livro, aberto, caixa, corte, cota, elipse, folha, fonte, lado, moldura, par_dif
TEMA = {259: 14.7, 267: 14.9, 279: 5.9, 65: 5.9}   # altura da linha "TEMA", medida no PDF a 150 dpi (o cab.csv mede a linha "ARTIGO")


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    alto = {int(q["p"]): float(q["cabecalho"]) for q in csv.DictReader(open(f"{pasta}/cab.csv"))}; alto.update(TEMA)
    cm = lambda v: f"{v / 10:.1f} cm".replace(".", ",")

    def medida(n, dpi, x):
        im = L.ed(n, dpi); k = dpi / 25.4; cota(ImageDraw.Draw(im), int(x * k), 0, int(alto[n] * k) - 3, cm(alto[n]), fonte(22)); return moldura(im)
    # 1. numero do caderno no pe: p. 78 e 79
    dpi = 80; a, b = medida(78, dpi, 28), L.ed(79, dpi); k = dpi / 25.4
    cota(ImageDraw.Draw(b), int(22 * k), 0, int(alto[79] * k) - 3, cm(alto[79]), fonte(22)); elipse(b, (10, 177.5, 22, 187.5), dpi, 4)
    folha("Erro 1 — o texto mais alto nas páginas com o número do caderno", "Páginas 78 e 79 (no livro, 80 e 81), de frente uma para a outra.",
          [(O, "no scan, os dois cabeçalhos estão na mesma altura", AZUL, aberto(L, 78, dpi)),
           (E, "a p. 79 tem o número 6 no pé (círculo), e o texto dela subiu 7 milímetros", LARANJA, lado([a, moldura(b)], ["p. 78: certa", "p. 79: mais alta"], 16))],
          A("erro-1-numero-do-caderno-p79.png"))
    # 2. aberturas: p. 278 e 279, e uma certa (267)
    dpi = 66
    folha("Erro 2 — o texto mais alto em dez aberturas e no índice", "A abertura da p. 267 (no livro, 269) saiu certa. A da p. 279 (no livro, 281) subiu.",
          [(O, "no scan, a linha \"TEMA VIII\" está quase na mesma altura nas duas", AZUL,
            lado([moldura(L.orig(n, dpi)) for n in (267, 279)], ["p. 267", "p. 279"], 60)),
           (E, "a p. 279 subiu 9 milímetros: \"TEMA VIII\" ficou a meio centímetro da beirada", LARANJA,
            lado([medida(267, dpi, 60), medida(279, dpi, 60)], ["p. 267: certa", "p. 279: mais alta"], 60))], A("erro-2-aberturas-p279.png"))
    # 3. paginas curtas mais baixas
    dpi = 58; ns = (238, 102, 160, 202, 284); leg = ["p. 238: certa", "p. 102", "p. 160", "p. 202", "p. 284"]
    folha("Erro 3 — quatro páginas curtas com o texto mais baixo", "Páginas 102, 160, 202 e 284 (no livro, 104, 162, 204 e 286), ao lado de uma curta que saiu certa.",
          [(O, "no scan, os cinco cabeçalhos estão quase na mesma altura", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 14, 16)),
           (E, "nas quatro, o texto desceu de 1,4 a 2,6 centímetros", LARANJA, lado([medida(n, dpi, 50) for n in ns], leg, 14, 16))],
          A("erro-3-paginas-curtas-mais-baixas.png"))
    # 4. o numero do caderno que sumiu
    dpi = 110; ns = (47, 63, 95, 127); leg = ["p. 47: o 4", "p. 63: o 5", "p. 95: o 7", "p. 127: o 9"]; a, b = [], []
    for n in ns:
        s = L.orig(n, dpi); elipse(s, (29.5, 206, 39.5, 215), dpi, 4); a.append(moldura(corte(s, (24, 184, 84, 215.8), dpi)))
        b.append(moldura(corte(L.ed(n, dpi), (8, 163, 68, 189.6), dpi)))
    folha("Erro 4 — o número do caderno sumiu do pé de quatro páginas", "O pé das páginas 47, 63, 95 e 127 (no livro, 49, 65, 97 e 129), de perto.",
          [(O, "o número pequeno do pé (círculo) diz ao encadernador a ordem dos cadernos", AZUL, lado(a, leg, 16)),
           (E, "o número não saiu; o texto está inteiro", LARANJA, lado(b, leg, 16))], A("erro-4-numero-do-caderno-sumiu.png"))
    # 5. em branco mais estreita
    dpi = 72; im = par_dif(L, 84, dpi)
    folha("Erro 5 — oito páginas em branco mais estreitas", "Páginas 84 e 85 (no livro, 86 e 87), de frente uma para a outra.",
          [(O, "no scan, as duas são do mesmo tamanho", AZUL, aberto(L, 84, dpi)),
           (E, "a p. 84, em branco, saiu 5 milímetros mais estreita que a p. 85", LARANJA, lado([im], ["p. 84: 12,6 cm de largura     p. 85: 13,1 cm de largura"], 16))],
          A("erro-5-em-branco-mais-estreita.png"))
    # 6. cortadas a mao
    dpi = 72; ns = (9, 112, 238); leg = ["p. 9 (no livro, 11)", "p. 112 (no livro, 114)", "p. 238 (no livro, 240)"]; ims = [L.ed(n, dpi) for n in ns]
    caixa(ims[0], (11, 10.5, 34, 17.5), dpi, 3)
    folha("Certo — as páginas cortadas à mão", "Três das 21 que quem editou cortou à mão.",
          [(O, "a faixa preta em pé é a sombra da dobra", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 36)),
           (E, "a sombra saiu e o texto ficou inteiro; na p. 9, \"TEMA I\" (quadro) está lá", LARANJA, lado([moldura(i) for i in ims], leg, 36))],
          A("certo-cortadas-a-mao.png"))
    # 7. os comentarios do leitor
    dpi = 72; ns = (24, 35, 56); leg = ["p. 24 (no livro, 26)", "p. 35 (no livro, 37)", "p. 56 (no livro, 58)"]
    folha("Certo — os comentários de um leitor não saíram", "O arquivo de origem trazia dois bilhetes amarelos e uma seta vermelha, postos por alguém no computador.",
          [(O, "o bilhete na p. 24 e na 35; a seta em cima do número 58", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 36)),
           (E, "nada disso saiu, e o texto e os números estão inteiros", LARANJA, lado([moldura(L.ed(n, dpi)) for n in ns], leg, 36))],
          A("certo-comentarios-do-leitor.png"))
    # 8. do scan: letra falhada (182) e linhas com degrau (166)
    dpi = 120; a = [corte(L.orig(182, dpi), (10, 34, 112, 86), dpi), corte(L.orig(166, dpi), (10, 34, 116, 130), dpi)]
    b = [corte(L.ed(182, dpi), (8, 12, 110, 64), dpi), corte(L.ed(166, dpi), (8, 12, 114, 108), dpi)]
    folha("Do scan — letras falhadas e uma página com degrau", "Pedaços da p. 182 (no livro, 184) e da p. 166 (no livro, 168).",
          [(O, "à esquerda, as letras já vêm falhadas; à direita, as linhas fazem um degrau", AZUL, lado([moldura(i) for i in a], ["p. 182", "p. 166"], 30)),
           (E, "saiu igual; as duas dão para ler", LARANJA, lado([moldura(i) for i in b], ["p. 182", "p. 166"], 30))], A("do-scan-p182-e-p166.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
