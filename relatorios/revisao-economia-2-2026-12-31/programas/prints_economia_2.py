"""Os prints de "Tratado de economia, volume II", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_economia_1.py.
Uso: python prints_economia_2.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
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
        im = L.ed(n, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(14); y = int(191.6 * k)
        v = q[n]["esq"] if n % 2 else w / k - q[n]["dir"]; a, b = (3, int(v * k)) if n % 2 else (int(w - v * k), w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 6), (x, y + 6)], fill=VERM, width=4)
        t = num(v); tw = f.getlength(t)
        d.text((b + 10, y - 11) if n % 2 else (a - tw - 10, y - 11), t, fill=VERM, font=f); return im

    def aberta(n, dpi, com_linha=False):
        """A folha do scan; com_linha desenha em vermelho onde ficou a linha da divisao."""
        im = render(L.o[n // 2], dpi)
        if com_linha: x = int(linha[n // 2] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    dpi = 66; leg = lambda prs: [f"p. {p} e {p + 1}" for p in prs]
    # 1. curtas mais baixas
    prs = (32, 66, 74)
    folha("Erro 1 — nas páginas curtas, o texto saiu mais baixo", "Páginas 33, 67 e 75 (no livro, 39, 73 e 81), cada uma com a página de frente.",
          [(O, "no scan, o cabeçalho das duas páginas está quase na mesma altura", AZUL, lado([aberta(p, dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página curta desceu: a seta mede quanto o cabeçalho dela ficou abaixo do da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(p + 1, dpi, q[p]["alto"], q[p + 1]["alto"])) for p in prs], leg(prs), 22, 18))], A("erro-1-paginas-curtas.png"))
    # 2. comecos de capitulo mais altos
    prs = (148, 154)
    folha("Erro 2 — nas páginas em que começa um capítulo, o texto saiu mais alto", "Páginas 149 e 155 (no livro, 155 e 161), cada uma com a página de frente.",
          [(O, "no scan, a última linha das duas páginas está quase na mesma altura", AZUL, lado([aberta(p, dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página do capítulo subiu: a seta mede quanto a última linha dela ficou acima da última linha da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(p + 1, dpi, q[p + 1]["pe"], q[p]["pe"])) for p in prs], leg(prs), 22, 18))], A("erro-2-comeco-de-capitulo.png"))
    # 3. dividida fora da dobra
    prs = (130, 150, 152, 164); lg = [f"p. {p} e {p + 1}" + (": certas" if p == 130 else "") for p in prs]; dp = 58
    folha("Erro 3 — a folha foi dividida fora da dobra, e o texto saiu do lugar para o lado", "Páginas 151, 152, 153, 164 e 165 (no livro, 157, 158, 159, 170 e 171), ao lado de duas certas. A seta mede o branco entre o texto e a dobra.",
          [(O, "a linha vermelha é onde o programa dividiu: na certa, junto da dobra; nas outras, quase 1 centímetro à direita dela", AZUL, lado([aberta(p, dp, True) for p in prs], lg, 20, 18)),
           (E, "a página da esquerda ficou mais longe da dobra, e a da direita, mais perto", LARANJA, lado([frente(dobra(p, dp), dobra(p + 1, dp)) for p in prs], lg, 20, 18))],
          A("erro-3-dividida-fora-da-dobra.png"))
    # 4. carimbo
    dp = 84
    folha("Erro 4 — a página do carimbo saiu mais alta que a vizinha", "Página 94 (no livro, 100), com a 95, que está de frente.",
          [(O, "no scan, o cabeçalho das duas está quase na mesma altura; o carimbo da biblioteca já está lá", AZUL, aberta(94, dp)),
           (E, "o carimbo passa do fim do texto, e a página inteira subiu; a seta mede quanto", LARANJA, frente(seta(94, dp, q[94]["alto"], q[95]["alto"], False), L.ed(95, dp)))], A("erro-4-carimbo.png"))
    # 5. em branco menores
    prs = (34, 122); dp = 72; ims = []
    for p in prs:
        im = frente(L.ed(p, dp), L.ed(p + 1, dp)); b = L.ed(p, dp); d = ImageDraw.Draw(im); x = b.width // 2
        d.line([(x, b.height + 6), (x, im.height - 4)], fill=VERM, width=4); d.text((x + 12, (b.height + im.height) // 2 - 12), "faltam 1,6 cm", fill=VERM, font=fonte(20)); ims.append(im)
    folha("Erro 5 — treze páginas em branco menores do que as outras", "Páginas 34 e 122 (no livro, 40 e 128), cada uma com a página de frente.",
          [(O, "no scan, as duas páginas da folha são do mesmo tamanho", AZUL, lado([aberta(p, dp) for p in prs], leg(prs), 30, 18)),
           (E, "a página em branco saiu 1,6 centímetro mais baixa e 2,1 mais estreita", LARANJA, lado(ims, leg(prs), 30, 18))], A("erro-5-em-branco-menores.png"))
    # certo: as cortadas a mao
    dp = 66
    def saiu(n):
        s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * dp); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    for k, prs in enumerate(((24, 70, 92, 94, 114), (115, 152, 220, 221))):
        folha(f"Certo — as nove páginas cortadas à mão não perderam texto ({k + 1} de 2)", "Páginas " + ", ".join(map(str, prs[:-1])) + f" e {prs[-1]}. No livro, some 6.",
              [(O, "em vermelho, o que não foi para o PDF: sombra, borda, letras da página vizinha e um número escrito à mão", AZUL, lado([saiu(n) for n in prs], [f"p. {n}" for n in prs], 22, 18)),
               (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, dp)) for n in prs], [f"p. {n}" for n in prs], 22, 18))], A(f"certo-cortadas-a-mao-{k + 1}.png"))
    # do scan
    dp = 92; so = {80: (26, 38, 128, 106), 94: (0, 148, 102, 216), 150: (24, 40, 126, 108), 220: (28, 112, 130, 180)}; se = {80: (28.5, 27, 130.5, 95), 94: (9.8, 124, 111.8, 192), 150: (23.5, 28, 125.5, 96), 220: (30, 100, 132, 168)}; lg = [f"p. {n}" for n in so]
    folha("Do scan — a letra torcida, o carimbo e o risco", "Pedaços das páginas 80, 94, 150 e 220 (no livro, 86, 100, 156 e 226).",
          [(O, "na 80 e na 150, a letra vem torcida; na 94, o carimbo cobre o começo de três linhas; na 220, há um risco embaixo do texto", AZUL, lado([moldura(corte(L.orig(n, dp), so[n], dp)) for n in so], lg, 20, 18)),
           (E, "saiu igual ao scan: nada se perdeu na edição", LARANJA, lado([moldura(corte(L.ed(n, dp), se[n], dp)) for n in so], lg, 20, 18))], A("do-scan-letra-torcida-carimbo-e-risco.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
