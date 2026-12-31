"""Os prints de "O homem perante o infinito", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em
vermelho. So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py.
Uso: python prints_homem_infinito.py <pasta com o.pdf, e.pdf e cab.csv (do cabecalho.py)> <saida>
"""
import csv, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lado_a_lado import onde
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, aberto, corte, cota, elipse, folha, fonte, lado, moldura


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    alto = {int(q["p"]): float(q["cabecalho"]) for q in csv.DictReader(open(f"{pasta}/cab.csv"))}
    cm = lambda v: f"{v / 10:.1f} cm".replace(".", ",")

    def medida(n, dpi, x):
        im = L.ed(n, dpi); k = dpi / 25.4; cota(ImageDraw.Draw(im), int(x * k), 0, int(alto[n] * k) - 3, cm(alto[n]), fonte(22)); return moldura(im)
    # 1. a folha 125: p. 248 e 249 mais baixas (com a 246-247 para comparar)
    dpi = 66; ns = (246, 247, 248, 249); xs = {246: 60, 247: 60, 248: 60, 249: 30}
    folha("Erro 1 — as duas últimas páginas com o texto mais baixo", "Páginas 246 a 249 (no livro, 250 a 253), na ordem do livro.",
          [(O, "no scan, o texto da folha das p. 248 e 249 está até um pouco mais alto que o da folha anterior", AZUL,
            lado([aberto(L, 246, dpi), aberto(L, 248, dpi)], ["p. 246 e 247 (folha 124 do scan)", "p. 248 e 249 (folha 125 do scan)"], 30)),
           (E, "o cabeçalho da 248 ficou 7 milímetros mais baixo que o da 246 e o da 247; a 249 desceu junto", LARANJA,
            lado([medida(n, dpi, xs[n]) for n in ns], ["p. 246: certa", "p. 247: certa", "p. 248: mais baixa", "p. 249: mais baixa"], 16))],
          A("erro-1-duas-ultimas-mais-baixas.png"))
    # 2. p. 215 mais baixa que a 214, com o tracinho de cima
    dpi = 80; k = dpi / 25.4; a, b = L.ed(214, dpi), L.ed(215, dpi)
    for im, n in ((a, 214), (b, 215)): cota(ImageDraw.Draw(im), int(22 * k), 0, int(alto[n] * k) - 3, cm(alto[n]), fonte(24))
    elipse(b, (74, 2.5, 82, 9.5), dpi, 4); s = L.orig(215, dpi); elipse(s, (86, 14.5, 95, 22.5), dpi, 4)
    folha("Erro 2 — a p. 215 com o texto mais baixo que o da página da frente", "Páginas 214 e 215 (no livro, 218 e 219).",
          [(O, "no scan as duas estão quase na mesma altura; há um tracinho solto acima do cabeçalho da 215 (círculo)", AZUL,
            lado([moldura(L.orig(214, dpi)), moldura(s)], ["p. 214", "p. 215"], 30)),
           (E, "o tracinho ficou, e o texto da 215 desceu: 5 milímetros de diferença entre as duas", LARANJA,
            lado([moldura(a), moldura(b)], ["p. 214", "p. 215"], 30))], A("erro-2-p215-mais-baixa.png"))
    # 3. (erro 2 tambem) p. 66: o pontinho da margem e o texto mais perto da dobra
    dpi = 80; k = dpi / 25.4; ims = []
    for n, dentro in ((64, 16.8), (66, 11.7)):
        im = L.ed(n, dpi); w = im.width; y = int(12 * k); d = ImageDraw.Draw(im); x0 = w - int(dentro * k)
        d.line([(x0, y), (w, y)], fill=VERM, width=4)
        d.text((w - 72, y - 32), cm(dentro), fill=VERM, font=fonte(20), stroke_width=4, stroke_fill="white")
        if n == 66: elipse(im, (7.5, 26, 16, 34.5), dpi, 4)
        ims.append(moldura(im))
    s = L.orig(66, dpi); elipse(s, (3, 42, 11.5, 50.5), dpi, 4)
    folha("Erro 2 — a p. 66 com o texto mais perto da dobra", "Páginas 64 e 66 (no livro, 68 e 70). Nas duas, a dobra do livro fica à direita.",
          [(O, "há um pontinho solto na margem esquerda da 66 (círculo)", AZUL, lado([moldura(L.orig(64, dpi)), moldura(s)], ["p. 64", "p. 66"], 30)),
           (E, "o texto da 66 ficou meio centímetro mais perto da dobra que o da 64 e o das outras", LARANJA, lado(ims, ["p. 64: como as outras", "p. 66"], 30))],
          A("erro-2-p66-perto-da-dobra.png"))
    # 4. as cortadas a mao: a p. 2 (a linha do pe), uma curta e uma com nota
    dpi = 72; ns = (2, 9, 197); leg = ["p. 2 (no livro, 6)", "p. 9 (no livro, 13)", "p. 197 (no livro, 201)"]
    ims = [L.ed(n, dpi) for n in ns]; k = dpi / 25.4; ImageDraw.Draw(ims[0]).rectangle([int(v * k) for v in (11, 187, 125, 199)], outline=VERM, width=3)
    folha("Certo — as páginas cortadas à mão", "Três das 29 que quem editou cortou à mão.",
          [(O, "a faixa preta em pé é a sombra da dobra", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 36)),
           (E, "a sombra saiu e o texto ficou inteiro; na p. 2 a linha do pé (quadro) está lá", LARANJA, lado([moldura(i) for i in ims], leg, 36))],
          A("certo-cortadas-a-mao.png"))
    # 5. do scan: a folha dobrada (215) e a marca preta (176)
    dpi = 120
    a = [corte(L.orig(215, dpi), (24, 38, 134, 88), dpi), corte(L.orig(176, dpi), (12, 40, 112, 76), dpi)]
    b = [corte(L.ed(215, dpi), (13, 26, 123, 76), dpi), corte(L.ed(176, dpi), (13, 23, 113, 59), dpi)]
    elipse(a[1], (2, 21, 13.5, 32), dpi, 4); elipse(b[1], (1, 21, 12.5, 32), dpi, 4)
    leg = ["p. 215 (no livro, 219), um pedaço", "p. 176 (no livro, 180), um pedaço"]
    folha("Do scan — duas páginas que pedem outra cópia", "O defeito já está no scan. A edição não piorou nem melhorou.",
          [(O, "à esquerda, a folha estava dobrada; à direita, uma marca preta tapa o \"p\" de \"aspectos\"", AZUL, lado([moldura(i) for i in a], leg, 40)),
           (E, "saiu igual; as duas dão para ler", LARANJA, lado([moldura(i) for i in b], leg, 40))], A("do-scan-p215-e-p176.png"))
    # 6. do scan: letra falhada no pe (p. 216 e a nota da 165)
    dpi = 150
    folha("Do scan — letras falhadas no pé das páginas", "O pé da página 165 (no livro, 169), de perto. É das piores.",
          [(O, "a nota já está falhada no scan", AZUL, moldura(corte(L.orig(165, dpi), (30, 186, 142, 216), dpi))),
           (E, "saiu quase igual: a última palavra mal se lê", LARANJA, moldura(corte(L.ed(165, dpi), (12, 176, 124, 200), dpi)))],
          A("do-scan-letras-falhadas-p165.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
