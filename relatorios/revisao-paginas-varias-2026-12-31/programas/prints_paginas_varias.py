"""Os prints de "Páginas várias", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_simbolica.py.
Uso: python prints_paginas_varias.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
"""
import csv, json, os, sys
import cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, corte, folha, fonte, lado, moldura, render
from cortadas_a_mao import sumido
from lado_a_lado import onde


def frente(a, b):
    """O livro aberto: a par a esquerda, a impar a direita, presas pelo alto."""
    a, b = moldura(a), moldura(b); t = Image.new("RGB", (a.width + b.width + 6, max(a.height, b.height)), "white")
    t.paste(a, (0, 0)); t.paste(b, (a.width + 6, 0)); return t


def main(pasta, projeto, saida):
    os.makedirs(saida, exist_ok=True); L = Livro(pasta); A = lambda n: os.path.join(saida, n)
    q = {int(r["p"]): {k: float(v) for k, v in r.items()} for r in csv.DictReader(open(f"{pasta}/lugar_papel.csv"))}
    linha = [f["posicao_corte"] for f in json.load(open(projeto, encoding="utf-8"))["folhas"]]
    num = lambda v: f"{v / 10:.1f} cm".replace(".", ",")

    def seta(im, n, dpi, y0, y1):
        """Seta em pe na margem de fora, de y0 a y1 (mm), com a medida entre ela e a beirada do papel ou logo abaixo, no branco."""
        k = dpi / 25.4; d = ImageDraw.Draw(im); f = fonte(16); t = num(abs(y1 - y0)); x = im.width - int(9 * k) if n % 2 else int(9 * k)
        d.line([(x, y0 * k), (x, y1 * k)], fill=VERM, width=4)
        for y in (y0, y1): d.line([(x - 7, y * k), (x + 7, y * k)], fill=VERM, width=4)
        tw = f.getlength(t); xt = min(max(x - tw / 2, 3), im.width - tw - 3); d.text((xt, max(y0, y1) * k + 5), t, fill=VERM, font=f); return im

    def dobra(im, n, dpi, y):
        """Seta deitada no branco entre o texto e a dobra, na altura y (mm), abaixo de tudo o que ha na pagina."""
        k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(15); y = int(y * k)
        v = q[n]["esq"] if n % 2 else w / k - q[n]["dir"]; a, b = (3, int(v * k)) if n % 2 else (int(w - v * k), w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 6), (x, y + 6)], fill=VERM, width=4)
        t = num(v); d.text((b + 10, y - 11) if n % 2 else (a - f.getlength(t) - 10, y - 11), t, fill=VERM, font=f); return im

    def aberta(n, dpi, com_linha=False):
        """A folha do scan; com_linha desenha em vermelho onde ficou a linha da divisao."""
        im = render(L.o[onde(n)[0] - 1], dpi)
        if com_linha: x = int(linha[onde(n)[0] - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    leg = lambda prs: [f"p. {p} e {p + 1}" for p in prs]
    # 1. paginas que terminam antes, mais baixas
    dpi = 72; prs = (110, 134, 206)
    folha("Erro 1 — nas páginas que acabam antes do pé, o texto saiu mais baixo", "Páginas 111, 135 e 207 (no livro, 115, 139 e 211), cada uma com a página de frente.",
          [(O, "no scan, o cabeçalho das duas páginas está quase na mesma altura", AZUL, lado([aberta(p, dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página da direita desceu: a seta mede quanto o cabeçalho dela ficou abaixo do da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(L.ed(p + 1, dpi), p + 1, dpi, q[p]["alto"], q[p + 1]["alto"])) for p in prs], leg(prs), 22, 18))], A("erro-1-paginas-que-acabam-antes.png"))
    # 2. comecos de texto mais altos (a pagina do comeco e a segunda do par)
    prs = ((82, 83), (172, 172), (176, 176)); lg = leg([p for p, _ in prs])
    def com_seta(p, a):
        v = p + 1 if a == p else p; s = seta(L.ed(a, dpi), a, dpi, q[a]["pe"], q[v]["pe"])
        return frente(s, L.ed(v, dpi)) if a == p else frente(L.ed(v, dpi), s)
    folha("Erro 2 — nas páginas em que começa um texto, ele saiu mais alto", "Páginas 83, 172 e 176 (no livro, 87, 176 e 180), cada uma com a página de frente.",
          [(O, "no scan, a última linha das duas páginas está quase na mesma altura", AZUL, lado([aberta(p, dpi) for p, _ in prs], lg, 22, 18)),
           (E, "a página do começo subiu: a seta mede quanto a última linha dela ficou acima da última linha da vizinha", LARANJA,
            lado([com_seta(*x) for x in prs], lg, 22, 18))], A("erro-2-comeco-de-texto.png"))
    # 1 e 2 de frente
    prs = (56, 118, 160)
    folha("Erros 1 e 2 juntos — uma página desceu e a de frente subiu", "Páginas 56 e 57, 118 e 119, 160 e 161 (no livro, 4 a mais): os piores casos do livro.",
          [(O, "no scan, o texto novo começa bem abaixo do cabeçalho da página da esquerda", AZUL, lado([aberta(p, dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a da esquerda desceu 6 milímetros e a da direita subiu de 7 a 9: a distância entre as duas mudou mais de 1 centímetro", LARANJA,
            lado([frente(L.ed(p, dpi), L.ed(p + 1, dpi)) for p in prs], leg(prs), 22, 18))], A("erros-1-e-2-de-frente.png"))
    # 3. a p. 97
    dp = 84
    p97 = seta(dobra(L.ed(97, dp), 97, dp, 208.5), 97, dp, q[96]["alto"], q[97]["alto"])
    folha("Erro 3 — na página 97, o texto saiu mais alto e mais perto da dobra", "Página 97 (no livro, 101), cortada à mão para guardar os carimbos da biblioteca, ao lado da 96.",
          [(O, "os carimbos estão embaixo do texto, no espaço vazio", AZUL, lado([aberta(96, dp)], ["p. 96 e 97"], 22, 18)),
           (E, "a seta em pé mede quanto o cabeçalho ficou acima do da vizinha; as deitadas, o branco entre o texto e a dobra", LARANJA,
            lado([frente(dobra(L.ed(96, dp), 96, dp, 208.5), p97)], ["p. 96 e 97"], 22, 18))], A("erro-3-pagina-97.png"))
    # 4. folhas divididas fora da dobra
    dp = 72
    for prs, quais, arq in (((134, 208, 228), "208, 228 e 229 (no livro, 212, 232 e 233)", "erro-4-dividida-fora-da-dobra-1.png"),
                            ((204, 220, 230), "205, 221, 230 e 231 (no livro, 209, 225, 234 e 235)", "erro-4-dividida-fora-da-dobra-2.png")):
        lg = [f"p. {p} e {p + 1}" + (": dividida na dobra, para comparar" if p == 134 else "") for p in prs]
        folha("Erro 4 — folhas divididas fora da dobra: o texto saiu fora do lugar para o lado", f"Páginas {quais}, cada uma com a página de frente.",
              [(O, "a linha vermelha é onde o programa dividiu a folha; a dobra é o risco escuro em pé, falhado nestas folhas", AZUL, lado([aberta(p, dp, True) for p in prs], lg, 22, 18)),
               (E, "a seta mede o branco entre o texto e a dobra; no resto do livro ele tem uns 2,6 cm na página da esquerda e 2 cm na da direita", LARANJA,
                lado([frente(dobra(L.ed(p, dp), p, dp, 203), dobra(L.ed(p + 1, dp), p + 1, dp, 203)) for p in prs], lg, 22, 18))], A(arq))
    # certo: as cortadas a mao
    dp = 72; prs = (66, 97, 146, 214)
    def saiu(n):
        s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * dp); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    folha("Certo — as páginas cortadas à mão não perderam texto", "Quatro das 31: páginas 66, 97, 146 e 214 (no livro, 70, 101, 150 e 218). As 31 foram abertas assim, uma por uma.",
          [(O, "em vermelho, o que não foi para o PDF: a sombra da dobra, as marcas do canto, pintinhas e, na 66, o começo das linhas da página vizinha", AZUL, lado([saiu(n) for n in prs], [f"p. {n}" for n in prs], 22, 18)),
           (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, dp)) for n in prs], [f"p. {n}" for n in prs], 22, 18))], A("certo-cortadas-a-mao.png"))
    # certo: as folhas tiradas
    dp = 72; f = lambda n: moldura(render(L.o[n - 1], dp))
    folha("Certo — o que foi tirado do livro não fazia falta", "A metade esquerda da folha 1 do scan e a folha 118 inteira.",
          [(O, "a metade esquerda da folha 1 está em branco; a folha 118 é a mesma 117 copiada outra vez, com o fim das linhas da direita entortado", AZUL,
            lado([f(1), f(117), f(118)], ["folha 1", "folha 117 (ficou)", "folha 118 (tirada)"], 26, 18)),
           (E, "o título ficou, e as duas páginas da folha 117 estão inteiras: são as últimas do livro", LARANJA,
            lado([moldura(L.ed(1, dp)), frente(L.ed(232, dp), L.ed(233, dp))], ["p. 1", "p. 232 e 233 (no livro, 236 e 237)"], 26, 18))], A("certo-folhas-tiradas.png"))
    # certo: os carimbos
    dp = 84; prs = (3, 4, 97); lg = [f"p. {n}" for n in prs]
    folha("Certo — os carimbos da biblioteca ficaram e não cobrem texto", "Páginas 3, 4 e 97 (no livro, a folha de rosto, a dos direitos e a 101).",
          [(O, "os carimbos e os riscos estão no espaço vazio das páginas", AZUL, lado([moldura(L.orig(n, dp)) for n in prs], lg, 22, 18)),
           (E, "saiu igual: nenhum texto coberto, nenhum pedaço do livro levado pelo corte", LARANJA, lado([moldura(L.ed(n, dp)) for n in prs], lg, 22, 18))], A("certo-carimbos.png"))
    # do scan: a pinta ao lado do texto; (x, y) da pinta em mm, no scan e no PDF
    dp = 100; so = {134: ((125, 126), (134, 124)), 148: ((127, 167), (134, 167)), 176: ((128, 157), (134, 151)), 214: ((129, 145), (134, 144))}
    lg = [f"p. {n}" for n in so]; ped = lambda im, c: moldura(corte(im, (c[0] - 52, c[1] - 20, c[0] + 12, c[1] + 20), dp))
    folha("Do scan — uma pintinha à direita do texto, em muitas páginas da esquerda", "Pedaços das páginas 134, 148, 176 e 214 (no livro, 138, 152, 180 e 218).",
          [(O, "uma pinta sempre à mesma distância do texto, do lado direito", AZUL, lado([ped(L.orig(n, dp), so[n][0]) for n in so], lg, 20, 18)),
           (E, "nestas ela ficou; em outras saiu. Não encosta no texto", LARANJA, lado([ped(L.ed(n, dp), so[n][1]) for n in so], lg, 20, 18))], A("do-scan-pinta-a-direita.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
