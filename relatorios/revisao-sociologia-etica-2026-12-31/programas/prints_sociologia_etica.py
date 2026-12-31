"""Os prints de "Sociologia fundamental e Etica fundamental", no modelo do girar: faixa azul = original, faixa laranja = editado, o que
olhar em vermelho. So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py.
Uso: python prints_sociologia_etica.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
"""
import csv, json, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, corte, elipse, folha, fonte, lado, moldura, render


def pilha(v, gap=8):
    """Imagens uma embaixo da outra."""
    t = Image.new("RGB", (max(i.width for i in v), sum(i.height + gap for i in v)), "white"); y = 0
    for i in v: t.paste(i, (0, y)); y += i.height + gap
    return t


def frente(a, b):
    """O livro aberto: a par a esquerda, a impar a direita, presas pelo alto."""
    a, b = moldura(a), moldura(b); t = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), "white")
    t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0)); return t


def main(pasta, projeto, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    q = {int(r["p"]): {k: float(v) for k, v in r.items()} for r in csv.DictReader(open(f"{pasta}/lugar_papel.csv"))}
    linha = [f["posicao_corte"] for f in json.load(open(projeto, encoding="utf-8"))["folhas"]]
    num = lambda v: f"{v / 10:.1f} cm".replace(".", ",")

    def dobra(n, dpi):
        """A pagina do PDF com a seta deitada no branco entre o texto e a dobra, no pe, abaixo da ultima linha."""
        im = L.ed(n, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(19); y = int(213 * k)
        v = q[n]["esq"] if n % 2 else w / k - q[n]["dir"]; a, b = (3, int(v * k)) if n % 2 else (int(w - v * k), w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 7), (x, y + 7)], fill=VERM, width=4)
        t = num(v); tw = f.getlength(t)
        d.text((b + 10, y - 14) if n % 2 else (a - tw - 10, y - 14), t, fill=VERM, font=f); return im

    def aberta(par_, dpi, com_linha=False):
        """A folha do scan; com_linha desenha em vermelho onde o Dividir pos a linha."""
        f = (par_ + 2) // 2; im = render(L.o[f - 1], dpi)
        if com_linha: x = int(linha[f - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    # 1. p. 8 e 9
    dpi = 72; prs = (6, 8); leg = ["p. 6 e 7: certas", "p. 8 e 9: fora do lugar"]
    folha("Erro 1 — o texto das páginas 8 e 9 ficou perto da dobra", "Páginas 8 e 9 (no livro, 12 e 13), ao lado de duas certas. A seta mede o branco entre o texto e a dobra.",
          [(O, "na folha das p. 8 e 9, a página da esquerda já estava mais para o lado da dobra", AZUL, lado([aberta(a, dpi) for a in prs], leg, 26, 18)),
           (E, "o texto da p. 8 saiu 1,3 centímetro mais perto da dobra do que o normal; o da p. 9, meio centímetro", LARANJA,
            lado([frente(dobra(a, dpi), dobra(a + 1, dpi)) for a in prs], leg, 26, 18))], A("erro-1-paginas-8-e-9.png"))
    # 2. a linha da divisao caiu fora da dobra
    dpi = 66; prs = (200, 204, 130); leg = ["p. 200 e 201: certas", "p. 204 e 205", "p. 130 e 131"]
    folha("Erro 2 — a folha foi dividida fora da dobra, e o texto saiu do lugar", "Páginas 204, 205, 130 e 131 (no livro, 208, 209, 134 e 135), ao lado de duas certas.",
          [(O, "a linha vermelha é onde o programa dividiu a folha: na certa, em cima da sombra da dobra; nas outras, cerca de 1 centímetro à direita dela", AZUL,
            lado([aberta(a, dpi, True) for a in prs], leg, 22, 18)),
           (E, "o branco entre o texto e a dobra encolheu na 205 e na 131, e cresceu na 130", LARANJA,
            lado([frente(dobra(a, dpi), dobra(a + 1, dpi)) for a in prs], leg, 22, 18))], A("erro-2-dividida-fora-da-dobra.png"))
    # 3. restos pretos da sombra
    dpi = 66; ns = (128, 130, 212); leg = [f"p. {n} (no livro, {n + 4})" for n in ns]; oo, ee = [], []
    for n in ns:
        im = L.ed(n, dpi); k = dpi / 25.4; ImageDraw.Draw(im).rounded_rectangle([int(131 * k), int(17 * k), int(148 * k), int(209 * k)], 12, outline=VERM, width=4); ee.append(moldura(im)); oo.append(moldura(L.orig(n, dpi)))
    folha("Erro 3 — pontos pretos da sombra da dobra na margem de três páginas", "Páginas 128, 130 e 212.",
          [(O, "nestas folhas, a sombra da dobra vem falhada, em pedacinhos", AZUL, lado(oo, leg, 26, 18)),
           (E, "os pedacinhos (dentro do quadro vermelho) foram para o PDF", LARANJA, lado(ee, leg, 26, 18))], A("erro-3-pontos-pretos-na-margem.png"))
    # 4. em branco menores
    dpi = 72; ims = []
    for a in (12, 138):
        im = frente(L.ed(a, dpi), L.ed(a + 1, dpi)); t = Image.new("RGB", (im.width, im.height + 6), "white"); t.paste(im, (0, 0)); h = L.ed(a, dpi).height; w = L.ed(a, dpi).width
        d = ImageDraw.Draw(t); x = w // 2; d.line([(x, h + 8), (x, im.height - 4)], fill=VERM, width=4); d.text((x + 12, (h + im.height) // 2 - 12), "faltam 2,9 cm", fill=VERM, font=fonte(20)); ims.append(t)
    leg = ["p. 12 e 13", "p. 138 e 139"]
    folha("Erro 4 — nove páginas em branco menores do que as outras", "Páginas 12 e 138 (no livro, 16 e 142), cada uma com a página de frente.",
          [(O, "no scan, as duas páginas da folha são do mesmo tamanho", AZUL, lado([aberta(a, dpi) for a in (12, 138)], leg, 30, 18)),
           (E, "a página em branco saiu 2,9 centímetros mais baixa e 0,7 centímetro mais estreita", LARANJA, lado(ims, leg, 30, 18))], A("erro-4-em-branco-menores.png"))
    # 5. cortadas e dividida a mao
    dpi = 60; ns = (5, 121, 126, 233, 242); leg = [f"p. {n}" for n in ns]
    folha("Certo — as páginas acertadas à mão", "Cinco das sete cortadas à mão. A p. 233 é a que também teve a folha dividida à mão.",
          [(O, "as faixas e os riscos pretos em pé são do scan", AZUL, lado([moldura(L.orig(n, dpi)) for n in ns], leg, 18, 18)),
           (E, "as faixas saíram, e o texto ficou inteiro, com o título TEMAS MORAIS da p. 233", LARANJA, lado([moldura(L.ed(n, dpi)) for n in ns], leg, 18, 18))], A("certo-acertadas-a-mao.png"))
    # 6. do scan
    dpi = 105; leg = ["p. 1", "p. 166", "p. 126"]; so = {1: (18, 72, 118, 122), 166: (8, 36, 108, 86), 126: (8, 16, 108, 66)}; se = {1: (11, 77, 111, 127), 166: (18, 40, 118, 90), 126: (18, 20, 118, 70)}
    b = L.ed(126, dpi); elipse(b, (87, 25, 102, 40.5), dpi, 3); ed = {1: L.ed(1, dpi), 166: L.ed(166, dpi), 126: b}
    folha("Do scan — título cortado, letra falhada e riscos", "Pedaços das páginas 1, 166 e 126 (no livro, 5, 170 e 130).",
          [(O, "o alto de Ética já vem cortado; o começo das linhas vem falhado; há dois riscos sobre o cabeçalho", AZUL, lado([moldura(corte(L.orig(n, dpi), so[n], dpi)) for n in so], leg, 22, 18)),
           (E, "o título e as letras saíram iguais ao scan; dos dois riscos, sobrou um pedaço (círculo)", LARANJA, lado([moldura(corte(ed[n], se[n], dpi)) for n in so], leg, 22, 18))], A("do-scan-p1-p166-p126.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
