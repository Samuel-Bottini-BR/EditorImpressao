"""Os prints de "Métodos lógicos e dialécticos, volume III", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em
vermelho. So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_metodos_logicos_2.py.
<pasta> tem o.pdf, e.pdf, lugar_papel.csv, v1.pdf e v2.pdf (os volumes I e II editados, para comparar o tamanho).
Uso: python prints_metodos_logicos_3.py <pasta> <projeto.json> <saida>
"""
import csv, json, os, sys
import cv2, fitz, numpy as np
from PIL import Image, ImageDraw, ImageOps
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

    def dobra(im, n, dpi, y=214):
        """Seta deitada no branco entre o texto e a dobra, na altura y (mm), abaixo de tudo o que ha na pagina."""
        k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(17); y = int(y * k)
        v = q[n]["esq"] if n % 2 else w / k - q[n]["dir"]; a, b = (3, int(v * k)) if n % 2 else (int(w - v * k), w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 6), (x, y + 6)], fill=VERM, width=4)
        t = num(v); d.text((b + 10, y - 12) if n % 2 else (a - f.getlength(t) - 10, y - 12), t, fill=VERM, font=f); return im

    def aberta(f, dpi, com_linha=False):
        """A folha f do scan; com_linha desenha em vermelho onde ficou a linha da divisao."""
        im = render(L.o[f - 1], dpi)
        if com_linha: x = int(linha[f - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    fl = lambda p: onde(p)[0]; leg = lambda prs: [f"p. {p} e {p + 1}" for p in prs]; dpi = 72; dp = 80
    # 1. a folha do livro ficou maior
    v = [fitz.open(f"{pasta}/{n}.pdf") for n in ("v1", "v2")]; H = 84
    def medida(im, l, a):
        """A pagina com o tamanho escrito embaixo, fora dela."""
        t = Image.new("RGB", (im.width, im.height + 34), "white"); t.paste(im, (0, 0)); s = f"{l} x {a} cm"
        f = fonte(20); ImageDraw.Draw(t).text(((im.width - f.getlength(s)) / 2, im.height + 4), s, fill=VERM, font=f); return t
    folha("Erro 1 — o livro inteiro saiu numa folha maior que a dos outros volumes", "Páginas 2 e 32, em branco, e uma página cheia de cada volume. As três de baixo estão na mesma escala.",
          [(O, "as páginas 2 e 32 do volume III estão em branco (a da esquerda, em cada folha). O programa contou o papel todo delas como se fosse texto", AZUL, lado([aberta(fl(2), dpi), aberta(fl(32), dpi)], leg((2, 32)), 22, 18)),
           ("EDITADO (os três volumes)", "as linhas têm a mesma largura nos três; o que cresceu no volume III foi o branco em volta", LARANJA,
            lado([medida(moldura(render(v[0][101], H)), "15,4", "21,5"), medida(moldura(render(v[1][99], H)), "14,4", "21,4"), medida(moldura(L.ed(100, H)), "16,3", "22,9")], ["volume I", "volume II", "volume III"], 30, 18))], A("erro-1-folha-maior.png"))
    # 2. divididas fora da dobra
    prs = (232, 236)
    folha("Erro 2 — folhas divididas fora da dobra, com o texto fora do lugar para o lado", "Páginas 232 e 233, 236 e 237 (no livro, 236 e 237, 240 e 241).",
          [(O, "a linha vermelha é onde o programa dividiu; a dobra é a sombra preta em pé, cerca de 1 centímetro à esquerda dela", AZUL, lado([aberta(fl(p), dp, True) for p in prs], leg(prs), 22, 18)),
           (E, "a seta mede o branco entre o texto e a dobra; no resto do livro, a página da direita tem uns 2,5 cm", LARANJA,
            lado([frente(L.ed(p, dp), dobra(L.ed(p + 1, dp), p + 1, dp)) for p in prs], leg(prs), 22, 18))], A("erro-2-dividida-fora-da-dobra-1.png"))
    prs = (238, 240)
    folha("Erro 2 — nas páginas da esquerda, sobra branco demais junto da dobra", "Páginas 238 e 239, 240 e 241 (no livro, 242 a 245).",
          [(O, "a linha vermelha é onde o programa dividiu; a dobra são os riscos pretos em pé, à esquerda dela", AZUL, lado([aberta(fl(p), dp, True) for p in prs], leg(prs), 22, 18)),
           (E, "a seta mede o branco entre o texto e a dobra; no resto do livro, são uns 2,9 cm na página da esquerda e 2,5 cm na da direita", LARANJA,
            lado([frente(dobra(L.ed(238, dp), 238, dp), dobra(L.ed(239, dp), 239, dp)), frente(dobra(L.ed(240, dp), 240, dp), L.ed(241, dp))], leg(prs), 22, 18))], A("erro-2-dividida-fora-da-dobra-2.png"))
    # 3. branca menor
    folha("Erro 3 — uma página em branco saiu menor que as outras", "Página 162, com a página de frente. Ao lado, a 128, em branco e do tamanho certo.",
          [(O, "no scan, as duas páginas de cada folha têm o mesmo tamanho", AZUL, lado([aberta(fl(p), dpi) for p in (162, 128)], leg((162, 128)), 22, 18)),
           (E, "a 162 ficou com 13,4 por 19,4 cm; todas as outras têm 16,3 por 22,9 cm", LARANJA, lado([frente(L.ed(p, dpi), L.ed(p + 1, dpi)) for p in (162, 128)], leg((162, 128)), 22, 18))], A("erro-3-branca-menor.png"))
    # sem estrago / do scan, para o lado
    folha("Mais uma folha dividida fora da dobra, sem estrago", "Páginas 244 e 245 (no livro, 248 e 249), a folha 130 do scan.",
          [(O, "a linha vermelha é onde o programa dividiu; a dobra é o risco preto em pé, 6 milímetros à direita dela", AZUL, lado([aberta(130, dp, True)], leg((244,)), 22, 18)),
           (E, "nenhuma letra cortada; os textos saíram 4 e 5 milímetros mais para a direita, e metade disso já vem do scan na 245", LARANJA, lado([frente(L.ed(244, dp), L.ed(245, dp))], leg((244,)), 22, 18))], A("folha-130-dividida-fora-da-dobra.png"))
    prs = (86, 158)
    folha("Já vem do scan — o texto fora do lugar para o lado", "Páginas 86 e 87, 158 e 159 (no livro, 90 e 91, 162 e 163).",
          [(O, "a linha vermelha é onde o programa dividiu, junto da dobra. Na 86 o texto está mais longe dela; na 158, mais perto", AZUL, lado([aberta(fl(p), dp, True) for p in prs], leg(prs), 22, 18)),
           (E, "a seta mede o branco entre o texto e a dobra; no resto do livro ele tem uns 2,9 cm na página da esquerda", LARANJA,
            lado([frente(dobra(L.ed(p, dp), p, dp), L.ed(p + 1, dp)) for p in prs], leg(prs), 22, 18))], A("do-scan-texto-para-o-lado.png"))
    # carimbos
    folha("Certo — o carimbo e a escrita da biblioteca não cobrem texto", "Páginas 4 e 97 (a 97 é a 101 do livro), cortadas à mão.",
          [(O, "p. 4: a escrita no canto do alto já está cortada na beira do scan; o carimbo fica no branco. p. 97: o carimbo está abaixo da última linha", AZUL, lado([moldura(L.orig(n, dp)) for n in (4, 97)], ["p. 4", "p. 97"], 22, 18)),
           (E, "guardados os dois, com o texto inteiro", LARANJA, lado([moldura(L.ed(n, dp)) for n in (4, 97)], ["p. 4", "p. 97"], 22, 18))], A("certo-carimbo-e-escrita.png"))

    # certo: as cortadas a mao
    def saiu(n):
        s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * dpi); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    for i, prs in enumerate(((1, 3, 4, 8, 36), (77, 97, 115, 141, 147), (148, 155, 156, 172, 210), (220, 222, 245, 246)), 1):
        lg = [f"p. {n}" for n in prs]
        folha("Certo — as páginas cortadas à mão não perderam texto", "Páginas " + ", ".join(map(str, prs[:-1])) + f" e {prs[-1]} do PDF.",
              [(O, "em vermelho, o que não foi para o PDF: sombra da dobra, beirada preta, marcas do canto e pintas soltas" + ("; na p. 1, também o número da biblioteca" if 1 in prs else "") + ("; nas p. 156 e 210, o que está encostado na direita é a página vizinha" if 210 in prs else ""), AZUL, lado([saiu(n) for n in prs], lg, 22, 18)),
               (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, dpi)) for n in prs], lg, 22, 18))], A(f"certo-cortadas-a-mao-{i}.png"))
    # certo: folhas repetidas
    folha("Certo — as folhas tiradas eram repetidas", "Folhas 95 e 96 (páginas 182 e 183 do livro), 50 e 49 (páginas 96 e 97 do livro).",
          [("TIRADAS (o scan)", "na 95, a página da direita foi fotografada com papel enrugado, e as linhas se quebram; a 50 está inteira", AZUL, lado([aberta(f, dp) for f in (95, 50)], ["folha 95", "folha 50"], 22, 18)),
           ("FICARAM (o scan)", "as mesmas páginas, com o texto inteiro. Na 49, o número 96 e a primeira palavra estão um pouco mais falhados que na 50", LARANJA, lado([aberta(f, dp) for f in (96, 49)], ["folha 96", "folha 49"], 22, 18))], A("certo-folhas-repetidas.png"))
    # do scan
    dp = 95
    def ori(n, m):
        """O mesmo pedaco no scan, achado por semelhanca (so tons de cinza, sem girar)."""
        g = lambda im: cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY); o = L.orig(n, dp); c = corte(L.ed(n, dp), m, dp)
        o = ImageOps.expand(o, 40, "white"); _, _, _, (x, y) = cv2.minMaxLoc(cv2.matchTemplate(g(o), g(c), cv2.TM_CCOEFF_NORMED))
        return moldura(o.crop((x, y, x + c.width, y + c.height)))
    for arq, so, sub, fr in (("do-scan-1.png", {18: (18, 136, 142, 200), 20: (18, 132, 142, 196), 26: (16, 140, 140, 204)}, "Páginas 18, 20 e 26 (no livro, 22, 24 e 30).",
                              "um objeto preto por cima do livro na hora de escanear tampa uma ou duas letras em cada lugar"),
                             ("do-scan-2.png", {235: (10, 12, 130, 76), 245: (18, 150, 142, 214)}, "Páginas 235 e 245 (no livro, 239 e 249).",
                              "p. 235: o número da página e o fim das primeiras linhas, borrados; p. 245: uma bola preta sobre duas letras de \"produzir-se\"")):
        lg = [f"p. {n}" for n in so]
        folha("Do scan — o defeito já estava lá, e a edição não piorou", sub,
              [(O, fr, AZUL, lado([ori(n, m) for n, m in so.items()], lg, 20, 18)),
               (E, "igual ao scan: nenhuma letra a menos", LARANJA, lado([moldura(corte(L.ed(n, dp), m, dp)) for n, m in so.items()], lg, 20, 18))], A(arq))


if __name__ == "__main__":
    main(*sys.argv[1:4])
