"""Os prints de "Métodos lógicos e dialécticos, volume II", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em
vermelho. So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_metodos_logicos_1.py.
Uso: python prints_metodos_logicos_2.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
"""
import csv, json, os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desenho_dos_prints import AZUL, LARANJA, VERM, O, E, Livro, caixa, corte, folha, fonte, lado, moldura, render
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
        """Seta em pe na margem de fora, de y0 a y1 (mm), com a medida logo abaixo, no branco."""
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

    def aberta(f, dpi, com_linha=False):
        """A folha f do scan; com_linha desenha em vermelho onde ficou a linha da divisao."""
        im = render(L.o[f - 1], dpi)
        if com_linha: x = int(linha[f - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    fl = lambda p: onde(p)[0]; leg = lambda prs: [f"p. {p} e {p + 1}" for p in prs]; dpi = 72
    # 0. as 16 paginas que faltam
    dp = 78; ind = caixa(L.orig(5, dp), (28, 107.6, 144, 130.6), dp, 3)
    folha("Faltam 16 páginas no próprio arquivo: da 81 à 96 do livro", "O exemplar que foi escaneado traz as páginas 65 a 80 duas vezes, e a 81 a 96 nenhuma vez.",
          [("NO SCAN", "índice: no quadro vermelho, cinco textos que começam nas páginas que faltam. Na folha 39, a 80 está ao lado da 65; na folha 47, a 80 está ao lado da 97", AZUL,
            lado([moldura(ind), aberta(39, dp), aberta(47, dp)], ["índice (p. 5 do PDF)", "folha 39: páginas 80 e 65", "folha 47: páginas 80 e 97"], 22, 18)),
           ("NO PDF", "a página 76 acaba no meio da frase, \"podemos ver que\"; a seguinte já é a 97 do livro, com outro assunto", LARANJA,
            lado([moldura(corte(L.ed(76, 100), (0, 130, 144, 214), 100)), moldura(corte(L.ed(77, 100), (0, 0, 144, 84), 100))], ["p. 76 (no livro, 80), o pé", "p. 77 (no livro, 97), o alto"], 22, 18))], A("faltam-16-paginas.png"))
    # 1. paginas que acabam antes, mais baixas
    prs = (36, 68, 204)
    folha("Erro 1 — nas páginas que acabam antes do pé, o texto saiu mais baixo", "Páginas 37, 69 e 205 (no livro, 41, 73 e 225), cada uma com a página de frente.",
          [(O, "no scan, o cabeçalho das duas páginas está quase na mesma altura", AZUL, lado([aberta(fl(p), dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página da direita desceu: a seta mede quanto o cabeçalho dela ficou abaixo do da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(L.ed(p + 1, dpi), p + 1, dpi, q[p]["alto"], q[p + 1]["alto"])) for p in prs], leg(prs), 22, 18))], A("erro-1-paginas-que-acabam-antes.png"))
    # 2. comecos de texto mais altos
    folha("Erro 2 — nas páginas em que começa um texto, ele saiu mais alto", "Páginas 52 e 55 (no livro, 56 e 59), cada uma com a página de frente.",
          [(O, "no scan, a última linha das duas páginas está quase na mesma altura", AZUL, lado([aberta(fl(p), dpi) for p in (52, 54)], leg((52, 54)), 22, 18)),
           (E, "a página do título subiu: a seta mede quanto a última linha dela ficou acima da última linha da vizinha", LARANJA,
            lado([frente(seta(L.ed(52, dpi), 52, dpi, q[52]["pe"], q[53]["pe"]), L.ed(53, dpi)), frente(L.ed(54, dpi), seta(L.ed(55, dpi), 55, dpi, q[55]["pe"], q[54]["pe"]))], leg((52, 54)), 22, 18))], A("erro-2-comeco-de-texto.png"))
    # 1 e 2 de frente
    prs = (32, 142, 214)
    folha("Erros 1 e 2 juntos — uma página desceu e a de frente subiu", "Páginas 32 e 33, 142 e 143, 214 e 215 (no livro, 36 e 37, 162 e 163, 234 e 235).",
          [(O, "no scan, o título da direita começa bem abaixo do cabeçalho da esquerda", AZUL, lado([aberta(fl(p), dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a da esquerda desceu 6 milímetros e a da direita subiu de 6 a 9: a distância entre as duas encolheu mais de 1 centímetro", LARANJA,
            lado([frente(L.ed(p, dpi), L.ed(p + 1, dpi)) for p in prs], leg(prs), 22, 18))], A("erros-1-e-2-de-frente.png"))
    # 3. as p. 4 e 81
    dp = 80
    folha("Erro 3 — guardar o carimbo e a escrita da biblioteca tirou o texto do lugar", "Páginas 4 e 81 (a 81 é a 101 do livro), cortadas à mão, cada uma com a página de frente.",
          [(O, "p. 4: a escrita está na beirada de fora. p. 81: o carimbo está embaixo do texto. Nenhum dos dois cobre texto", AZUL, lado([aberta(fl(4), dp), aberta(fl(80), dp)], ["p. 4 e 5", "p. 80 e 81"], 22, 18)),
           (E, "p. 4: a seta mede o branco entre o texto e a dobra; no scan ele tem uns 2,4 cm. p. 81: a seta mede quanto o cabeçalho ficou acima do da vizinha; no scan, meio centímetro", LARANJA,
            lado([frente(dobra(L.ed(4, dp), 4, dp, 204), L.ed(5, dp)), frente(L.ed(80, dp), seta(L.ed(81, dp), 81, dp, q[81]["alto"], q[80]["alto"]))], ["p. 4 e 5", "p. 80 e 81"], 22, 18))], A("erro-3-carimbo-e-escrita.png"))
    # 4. texto fora do lugar para o lado
    prs = (216, 222)
    folha("Erro 4 — três páginas com o texto fora do lugar para o lado", "Páginas 216, 222 e 223 (no livro, 236, 242 e 243). A 217 está no lugar.",
          [(O, "nestas folhas o livro estava mais para a direita no vidro do scanner; a linha vermelha é onde o programa dividiu, bem na dobra", AZUL, lado([aberta(fl(p), dp, True) for p in prs], leg(prs), 22, 18)),
           (E, "a seta mede o branco entre o texto e a dobra; no resto do livro ele tem uns 1,8 cm na página da esquerda e 1,6 cm na da direita", LARANJA,
            lado([frente(dobra(L.ed(216, dp), 216, dp, 204), L.ed(217, dp)), frente(dobra(L.ed(222, dp), 222, dp, 204), dobra(L.ed(223, dp), 223, dp, 204))], leg(prs), 22, 18))], A("erro-4-texto-para-o-lado.png"))
    # 5. brancas menores
    prs = (2, 6, 196)
    folha("Erro 5 — três páginas em branco saíram menores que as outras", "Páginas 2, 6 e 196, cada uma com a página de frente.",
          [(O, "no scan, as duas páginas têm o mesmo tamanho", AZUL, lado([aberta(fl(p), dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página em branco ficou com 13,5 por 19,7 cm; as outras têm 14,4 por 21,4 cm", LARANJA, lado([frente(L.ed(p, dpi), L.ed(p + 1, dpi)) for p in prs], leg(prs), 22, 18))], A("erro-5-brancas-menores.png"))
    # certo: as cortadas a mao
    def saiu(n):
        s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * dpi); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    for prs, arq in (((1, 4, 11, 78), "certo-cortadas-a-mao-1.png"), ((81, 149, 221, 231), "certo-cortadas-a-mao-2.png")):
        lg = [f"p. {n}" for n in prs]
        folha("Certo — as páginas cortadas à mão não perderam texto", "Páginas " + ", ".join(map(str, prs[:-1])) + f" e {prs[-1]} do PDF.",
              [(O, "em vermelho, o que não foi para o PDF: sombra da dobra, beirada preta, marcas do canto e sujeira solta" + ("; na p. 1, também o número da biblioteca, quase apagado" if 1 in prs else ""), AZUL, lado([saiu(n) for n in prs], lg, 22, 18)),
               (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, dpi)) for n in prs], lg, 22, 18))], A(arq))
    # certo: folhas com papel por cima
    folha("Certo — das folhas fotografadas duas vezes, ficou a inteira", "Folhas 61 e 62 (páginas 104 e 105), 80 e 81 (páginas 140 e 141) do scan.",
          [("TIRADAS (o scan)", "um papel dobrado tampa o canto de baixo da página da direita", AZUL, lado([aberta(f, dp) for f in (61, 80)], ["folha 61", "folha 80"], 22, 18)),
           ("FICARAM (o scan)", "as mesmas páginas, com o texto inteiro", LARANJA, lado([aberta(f, dp) for f in (62, 81)], ["folha 62", "folha 81"], 22, 18))], A("certo-folhas-repetidas.png"))
    # a folha 125
    folha("Uma folha dividida fora da dobra, sem estrago", "Páginas 228 e 229 (no livro, 248 e 249), a folha 125 do scan.",
          [(O, "a linha vermelha é onde o programa dividiu; a dobra são os risquinhos em pé à esquerda dela, a 1,3 cm", AZUL, lado([aberta(125, dp, True)], ["p. 228 e 229"], 22, 18)),
           (E, "nenhuma letra cortada; o texto da 229 ficou 3 milímetros mais perto da dobra que nas outras", LARANJA, lado([frente(L.ed(228, dp), L.ed(229, dp))], ["p. 228 e 229"], 22, 18))], A("folha-125-dividida-fora-da-dobra.png"))
    # do scan
    dp = 95; so = {20: (12, 16, 132, 80), 223: (16, 10, 136, 74), 163: (12, 10, 132, 74)}
    def ori(n, m):
        """O mesmo pedaco no scan, achado por semelhanca (so tons de cinza, sem girar)."""
        g = lambda im: cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY); o = L.orig(n, dp); c = corte(L.ed(n, dp), m, dp)
        o = ImageOps.expand(o, 40, "white"); _, _, _, (x, y) = cv2.minMaxLoc(cv2.matchTemplate(g(o), g(c), cv2.TM_CCOEFF_NORMED))
        return moldura(o.crop((x, y, x + c.width, y + c.height)))
    lg = [f"p. {n}" for n in so]
    folha("Do scan — o defeito já estava lá, e a edição não piorou", "Páginas 20, 223 e 163 (no livro, 24, 243 e 183).",
          [(O, "p. 20: papel dobrado, metade de cada linha sai um degrau acima; p. 223: letras falhadas no alto; p. 163: o fim das linhas, torcido", AZUL, lado([ori(n, m) for n, m in so.items()], lg, 20, 18)),
           (E, "igual ao scan: nenhuma letra a menos", LARANJA, lado([moldura(corte(L.ed(n, dp), m, dp)) for n, m in so.items()], lg, 20, 18))], A("do-scan.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
