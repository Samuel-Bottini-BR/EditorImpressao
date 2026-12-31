"""Os prints de "Praticas de oratoria", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; as medidas vem do lugar_no_papel.py.
Uso: python prints_praticas_oratoria.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <saida>
"""
import csv, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, aberto, corte, cota, elipse, folha, fonte, lado, moldura


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    q = {int(r["p"]): {k: float(v) for k, v in r.items()} for r in csv.DictReader(open(f"{pasta}/lugar_papel.csv"))}
    num = lambda v: f"{v / 10:.1f} cm".replace(".", ",")

    def alto(n, dpi, x):
        im = L.ed(n, dpi); k = dpi / 25.4; cota(ImageDraw.Draw(im), int(x * k), 0, int(q[n]["alto"] * k) - 3, num(q[n]["alto"]), fonte(21)); return im

    def margem(im, n, dpi, esquerda, y=203, ao_lado=False):
        """Seta deitada no branco da esquerda ou da direita, no pe (onde nao ha texto), com a medida de verdade embaixo ou ao lado."""
        k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(20); y = int(y * k)
        a, b = (3, int(q[n]["esq"] * k) - 2) if esquerda else (int(q[n]["dir"] * k) + 2, w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 8), (x, y + 8)], fill=VERM, width=4)
        t = num(q[n]["esq"] if esquerda else w / k - q[n]["dir"]); tw = f.getlength(t)
        d.text((b + 12, y - 14) if ao_lado else (min(max(4, (a + b) / 2 - tw / 2), w - tw - 4), y + 9), t, fill=VERM, font=f); return im

    def dentro(n, dpi): return margem(L.ed(n, dpi), n, dpi, n % 2 == 1)

    def frente(a, b):
        a, b = moldura(a), moldura(b); t = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), "white")
        t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0)); return t

    # 1. p. 98 e 99
    dpi = 78; b = margem(alto(99, dpi, 50), 99, dpi, True, 5, True); elipse(b, (132, 206, 146, 217), dpi, 4)
    folha("Erro 1 — a página 99 saiu mais alta, perto da dobra e com uma mancha preta", "Páginas 98 e 99 (no livro, 100 e 101), de frente uma para a outra.",
          [(O, "no scan, as duas começam quase na mesma altura", AZUL, aberto(L, 98, dpi)),
           (E, "a p. 99 ficou 9 milímetros acima da p. 98 e a 1,1 cm da dobra (o normal é 2,2), e a mancha do canto do scan veio junto (círculo)", LARANJA, frente(alto(98, dpi, 50), b))],
          A("erro-1-pagina-99.png"))
    # 2. nove paginas perto da dobra
    dpi = 60; pares = ((136, 137), (94, 95), (204, 205)); leg = ["p. 136 e 137: certas", "p. 94 (à esquerda) saiu do lugar", "p. 205 (à direita) saiu do lugar"]
    fr = [frente(dentro(a, dpi), dentro(b, dpi)) for a, b in pares]
    folha("Erro 2 — em nove páginas o texto ficou perto demais da dobra", "A seta mede o branco entre o texto e a dobra. Páginas 94 e 205 (no livro, 96 e 207), ao lado de duas certas.",
          [(O, "na p. 94 e na p. 205 o texto já estava perto da faixa preta da dobra", AZUL, lado([aberto(L, a, dpi - 4) for a, _ in pares], leg, 22, 17)),
           (E, "o branco da dobra é de cerca de 2,2 cm nas certas e de 1,4 cm nas duas", LARANJA, lado(fr, leg, 22, 17))], A("erro-2-perto-da-dobra.png"))
    # 3. p. 196 e 84
    dpi = 66; e196, e84 = (margem(L.ed(n, dpi), n, dpi, True) for n in (196, 84))
    folha("Erro 3 — duas páginas com o texto fora do lugar para o lado", "Páginas 196 e 84 (no livro, 198 e 86). A seta mede o branco da esquerda; nas outras páginas ele é de 2,2 cm.",
          [(O, "a p. 196 tem poucas linhas, e curtas; a p. 84 tem pontinhos soltos na margem", AZUL, lado([moldura(L.orig(n, dpi)) for n in (196, 84)], ["p. 196", "p. 84"], 60)),
           (E, "a p. 196 foi 1,1 cm para a dobra; a p. 84 foi meio centímetro para fora", LARANJA, lado([moldura(e196), moldura(e84)], ["p. 196", "p. 84"], 60))],
          A("erro-3-p196-e-p84.png"))
    # 4. aberturas
    dpi = 62; ns = (49, 13, 61, 135); leg = ["p. 49: certa", "p. 13", "p. 61", "p. 135"]
    folha("Erro 4 — o texto um pouco mais alto em sete aberturas de capítulo", "Páginas 13, 61 e 135 (no livro, 15, 63 e 137), ao lado de uma abertura que saiu certa.",
          [(O, "no scan, os quatro títulos estão quase na mesma altura", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 14, 17)),
           (E, "nas três, o título subiu cerca de meio centímetro", LARANJA, lado([moldura(alto(n, dpi, 27)) for n in ns], leg, 14, 17))], A("erro-4-aberturas.png"))
    # 5. brancas
    dpi = 72; a, b = moldura(L.ed(8, dpi)), moldura(L.ed(9, dpi)); t = Image.new("RGB", (a.width + b.width + 6, b.height + 14), "white"); t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0))
    d = ImageDraw.Draw(t); d.ellipse([10, a.height - 14, a.width - 10, b.height + 12], outline=VERM, width=4)
    folha("Erro 5 — duas páginas em branco mais baixas", "Páginas 8 e 9 (no livro, 10 e 11), de frente uma para a outra.",
          [(O, "no scan, as duas são do mesmo tamanho", AZUL, aberto(L, 8, dpi)),
           (E, "a p. 8 acaba 4 milímetros antes da p. 9 (círculo); a p. 2 é igual", LARANJA, lado([t], ["p. 8: 21,7 cm de altura        p. 9: 22,1 cm de altura"], 16))], A("erro-5-em-branco-mais-baixa.png"))
    # 6. restos pretos do alto
    dpi = 105; c = {54: (14, 1, 32, 8), 76: (6, 1, 26, 8), 174: (7, 1, 31, 8), 188: (19, 1, 37, 8), 3: (132, 1, 148, 9), 79: (136, 1, 147, 9)}; oo, ee = [], []
    for n, el in c.items():
        x = 0 if el[0] < 80 else 72; im = L.ed(n, dpi); elipse(im, el, dpi, 3); ee.append(moldura(corte(im, (x, 0, x + 80, 27), dpi)))
        s = L.orig(n, dpi); x = 0 if el[0] < 80 else s.width / dpi * 25.4 - 80; oo.append(moldura(corte(s, (x, 0, x + 80, 27), dpi)))
    leg = [f"p. {n}" for n in c]; dois = lambda v: [lado(v[i:i + 3], leg[i:i + 3], 14, 17) for i in (0, 3)]

    def pilha(v):
        t = Image.new("RGB", (max(i.width for i in v), sum(i.height + 6 for i in v)), "white"); y = 0
        for i in v: t.paste(i, (0, y)); y += i.height + 6
        return t
    folha("Erro 6 — um risco preto no alto de seis páginas", "O alto das páginas 54, 76, 174, 188, 3 e 79 (no livro, 56, 78, 176, 190, 5 e 81), de perto.",
          [(O, "a faixa preta é a beirada do vidro do scanner", AZUL, pilha(dois(oo))), (E, "sobrou um resto dela (círculo), de 3 milímetros a 1,8 centímetro", LARANJA, pilha(dois(ee)))], A("erro-6-risco-no-alto.png"))
    # 7. o numero do caderno
    dpi = 72; s = L.orig(79, dpi); elipse(s, (13.5, 163, 24, 173), dpi, 4)
    folha("Erro 7 — o número do caderno não saiu na página 79", "Página 79 (no livro, 81).",
          [(O, "o 6 impresso ao lado da dobra (círculo) diz ao encadernador a ordem dos cadernos", AZUL, lado([moldura(s)], ["p. 79"])),
           (E, "o 6 não saiu; o texto está inteiro", LARANJA, lado([moldura(L.ed(79, dpi))], ["p. 79"]))], A("erro-7-numero-do-caderno.png"))
    # 8. cortadas a mao
    dpi = 66; ns = (139, 204, 210); leg = [f"p. {n} (no livro, {n + 2})" for n in ns]
    folha("Certo — as 42 páginas cortadas à mão", "Três delas.",
          [(O, "a faixa preta em pé é a sombra da dobra; na p. 204 aparecem letras da página vizinha", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 30)),
           (E, "a sombra e as letras da vizinha saíram, e o texto ficou inteiro", LARANJA, lado([moldura(L.ed(n, dpi)) for n in ns], leg, 30))], A("certo-cortadas-a-mao.png"))
    # 9. do scan
    dpi = 105; a = [corte(L.orig(130, dpi), (18, 14, 136, 74), dpi), corte(L.orig(220, dpi), (12, 10, 130, 70), dpi)]
    im = L.ed(220, dpi); elipse(im, (110.5, 6, 120.7, 13), dpi, 3); b = [corte(L.ed(130, dpi), (16, 4, 134, 64), dpi), corte(im, (14, 4, 132, 64), dpi)]
    folha("Do scan — letra falhada, linhas quebradas e um pontinho", "Pedaços da p. 130 (no livro, 132) e da p. 220 (no livro, 222).",
          [(O, "à esquerda, a letra já vem falhada; à direita, as linhas fazem um degrau", AZUL, lado([moldura(i) for i in a], ["p. 130", "p. 220"], 24)),
           (E, "saiu igual; o pontinho preto do alto (círculo) aparece em quase todas as páginas pares", LARANJA, lado([moldura(i) for i in b], ["p. 130", "p. 220"], 24))], A("do-scan-p130-e-p220.png"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
