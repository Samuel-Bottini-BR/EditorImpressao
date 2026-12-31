"""Os prints de "Tratado de economia, volume I", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_teoria_conhecimento.py.
Uso: python prints_economia_1.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
"""
import csv, json, os, sys
import cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, corte, folha, fonte, lado, moldura, render
from cortadas_a_mao import sumido


def frente(a, b):
    """O livro aberto: a par a esquerda, a impar a direita, presas pelo alto."""
    a, b = moldura(a), moldura(b); t = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), "white")
    t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0)); return t


def main(pasta, projeto, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    q = {int(r["p"]): {k: float(v) for k, v in r.items()} for r in csv.DictReader(open(f"{pasta}/lugar_papel.csv"))}
    linha = [f["posicao_corte"] for f in json.load(open(projeto, encoding="utf-8"))["folhas"]]
    num = lambda v: f"{v / 10:.1f} cm".replace(".", ",")

    def seta(n, dpi, y0, y1, dentro=True):
        """A pagina do PDF com a seta em pe na margem de fora, de y0 a y1 (mm), e a medida ao lado (para dentro da pagina, ou para fora), tudo no branco."""
        im = L.ed(n, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); f = fonte(19); t = num(abs(y1 - y0))
        x = int((q[n]["dir"] + 6) * k) if n % 2 else int(25 * k)
        d.line([(x, y0 * k), (x, y1 * k)], fill=VERM, width=4)
        for y in (y0, y1): d.line([(x - 7, y * k), (x + 7, y * k)], fill=VERM, width=4)
        d.text((x + 11 if (n % 2 == 0) == dentro else x - f.getlength(t) - 11, (y0 + y1) / 2 * k - 14), t, fill=VERM, font=f); return im

    def dobra(n, dpi):
        """A pagina do PDF com a seta deitada no branco entre o texto e a dobra, no pe, abaixo da ultima linha."""
        im = L.ed(n, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(18); y = int(191.2 * k)
        v = q[n]["esq"] if n % 2 else w / k - q[n]["dir"]; a, b = (3, int(v * k)) if n % 2 else (int(w - v * k), w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 6), (x, y + 6)], fill=VERM, width=4)
        t = num(v); tw = f.getlength(t)
        d.text((b + 10, y - 13) if n % 2 else (a - tw - 10, y - 13), t, fill=VERM, font=f); return im

    def aberta(n, dpi, com_linha=False):
        """A folha do scan; com_linha desenha em vermelho onde ficou a linha da divisao."""
        im = render(L.o[n // 2 - 1], dpi)
        if com_linha: x = int(linha[n // 2 - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    dpi = 66; leg = lambda prs: [f"p. {p} e {p + 1}" for p in prs]
    # 1. curtas mais baixas
    prs = (22, 64, 98); alto = 21.3
    folha("Erro 1 — nas páginas curtas, o texto saiu mais baixo", "Páginas 23, 65 e 99 (no livro, 27, 69 e 103), cada uma com a página de frente.",
          [(O, "no scan, o cabeçalho das duas páginas está na mesma altura", AZUL, lado([aberta(p, dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página curta desceu: a seta mede quanto o cabeçalho dela ficou abaixo do da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(p + 1, dpi, q[p]["alto"], q[p + 1]["alto"])) for p in prs], leg(prs), 22, 18))], A("erro-1-paginas-curtas.png"))
    # 2. aberturas mais altas
    prs = (28, 132, 140)
    ims = []
    for p in prs:
        ab = p if q[p]["pe"] < q[p + 1]["pe"] else p + 1; viz = 2 * p + 1 - ab; s = seta(ab, dpi, q[ab]["pe"], q[viz]["pe"])
        ims.append(frente(s if ab == p else L.ed(p, dpi), s if ab == p + 1 else L.ed(p + 1, dpi)))
    folha("Erro 2 — nas páginas em que começa um capítulo, o texto saiu mais alto", "Páginas 29, 132 e 140 (no livro, 33, 136 e 144), cada uma com a página de frente.",
          [(O, "no scan, a última linha das duas páginas está na mesma altura", AZUL, lado([aberta(p, dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página do capítulo subiu: a seta mede quanto a última linha dela ficou acima da última linha da vizinha", LARANJA, lado(ims, leg(prs), 22, 18))], A("erro-2-comeco-de-capitulo.png"))
    # 3. dividida fora da dobra
    prs = (112, 96, 108, 116); lg = [f"p. {p} e {p + 1}" + (": certas" if p == 112 else "") for p in prs]; dp = 58
    folha("Erro 3 — a folha foi dividida fora da dobra, e o texto saiu do lugar para o lado", "Páginas 97, 109 e 116 (no livro, 101, 113 e 120), ao lado de duas certas. A seta mede o branco entre o texto e a dobra.",
          [(O, "a linha vermelha é onde o programa dividiu: na certa, junto da dobra; nas outras, cerca de 1 centímetro ao lado dela", AZUL, lado([aberta(p, dp, True) for p in prs], lg, 20, 18)),
           (E, "as p. 97, 109 e 116 ficaram 5 a 6 milímetros mais longe da dobra que as outras", LARANJA, lado([frente(dobra(p, dp) if p != 96 else L.ed(p, dp), dobra(p + 1, dp)) for p in prs], lg, 20, 18))],
          A("erro-3-dividida-fora-da-dobra.png"))
    # 4. carimbo
    dp = 84
    folha("Erro 4 — a página do carimbo saiu mais alta que a vizinha", "Página 96 (no livro, 100), com a 97, que está de frente.",
          [(O, "no scan, o cabeçalho das duas está na mesma altura; o carimbo da biblioteca já está lá", AZUL, aberta(96, dp)),
           (E, "o carimbo passa do fim do texto, e a página inteira subiu; a seta mede quanto", LARANJA, frente(seta(96, dp, q[96]["alto"], q[97]["alto"], False), L.ed(97, dp)))], A("erro-4-carimbo.png"))
    # 5. em branco menores
    prs = (18, 24); dp = 72; ims = []
    for p in prs:
        im = frente(L.ed(p, dp), L.ed(p + 1, dp)); b = L.ed(p, dp); d = ImageDraw.Draw(im); x = b.width // 2
        d.line([(x, b.height + 6), (x, im.height - 4)], fill=VERM, width=4); d.text((x + 12, (b.height + im.height) // 2 - 12), "faltam 1,6 cm", fill=VERM, font=fonte(20)); ims.append(im)
    folha("Erro 5 — duas páginas em branco menores do que as outras", "Páginas 18 e 24 (no livro, 22 e 28), cada uma com a página de frente.",
          [(O, "no scan, as duas páginas da folha são do mesmo tamanho", AZUL, lado([aberta(p, dp) for p in prs], leg(prs), 30, 18)),
           (E, "a página em branco saiu 1,6 centímetro mais baixa e 2,3 mais estreita", LARANJA, lado(ims, leg(prs), 30, 18))], A("erro-5-em-branco-menores.png"))
    # 6. folha de rosto
    dp = 80; k = dp / 25.4; im = L.ed(3, dp); d = ImageDraw.Draw(im); f = fonte(20); y0, y1 = 121 * k, 169 * k
    for a, b in ((1, 13), (119, 145)):
        y = 145 * k; d.line([(a * k, y), (b * k, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x * k, y - 7), (x * k, y + 7)], fill=VERM, width=4)
    s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, 3), cv2.COLOR_BGR2RGB)); h = im.height; s = s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    folha("Erro 6 — a faixa cinzenta da folha de rosto foi cortada dos dois lados", "Página 3 (no livro, 7).",
          [(O, "a faixa vai de uma ponta à outra do papel", AZUL, moldura(L.orig(3, dp))),
           (E, "a faixa acaba antes, com branco dos dois lados (as setas); à direita, em vermelho, o que não foi para o PDF", LARANJA, lado([moldura(im), s], ["p. 3", "p. 3: o que saiu"], 40, 18))], A("erro-6-folha-de-rosto.png"))
    # certo: as cortadas a mao
    dp = 66; prs = (4, 63, 96)
    def saiu(n):
        s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * dp); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    folha("Certo — as três páginas cortadas à mão não perderam texto", "Páginas 4, 63 e 96 (no livro, 8, 67 e 100).",
          [(O, "em vermelho, o que não foi para o PDF: sombra, borda, um risco e um número escrito à mão na margem", AZUL, lado([saiu(n) for n in prs], [f"p. {n}" for n in prs], 26, 18)),
           (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, dp)) for n in prs], [f"p. {n}" for n in prs], 26, 18))], A("certo-cortadas-a-mao.png"))
    # do scan
    dp = 100; so = {96: (6, 138, 108, 206), 200: (24, 30, 126, 98), 161: (27, 127, 129, 195)}; se = {96: (6, 125, 108, 193), 200: (24, 19, 126, 87), 161: (17, 116, 119, 184)}; lg = [f"p. {n}" for n in so]
    folha("Do scan — o carimbo, as linhas com degrau e as letras falhadas", "Pedaços das páginas 96, 200 e 161 (no livro, 100, 204 e 165).",
          [(O, "o carimbo cobre o começo de quatro linhas; na 200, há um degrau no meio das linhas; na 161, faltam pedaços de letra", AZUL, lado([moldura(corte(L.orig(n, dp), so[n], dp)) for n in so], lg, 22, 18)),
           (E, "saiu igual ao scan: nada se perdeu na edição", LARANJA, lado([moldura(corte(L.ed(n, dp), se[n], dp)) for n in so], lg, 22, 18))], A("do-scan-carimbo-e-letras.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
