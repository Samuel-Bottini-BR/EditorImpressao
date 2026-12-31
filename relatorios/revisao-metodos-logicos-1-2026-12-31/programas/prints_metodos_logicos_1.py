"""Os prints de "Métodos lógicos e dialécticos, volume I", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em
vermelho. So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_paginas_varias.py.
Uso: python prints_metodos_logicos_1.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
"""
import csv, json, os, sys
import cv2, numpy as np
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
    # 1. paginas que acabam antes, mais baixas
    prs = (50, 198, 202)
    folha("Erro 1 — nas páginas que acabam antes do pé, o texto saiu mais baixo", "Páginas 51, 199 e 203 (no livro, 55, 203 e 207), cada uma com a página de frente.",
          [(O, "no scan, o cabeçalho das duas páginas está quase na mesma altura", AZUL, lado([aberta(fl(p), dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página da direita desceu: a seta mede quanto o cabeçalho dela ficou abaixo do da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(L.ed(p + 1, dpi), p + 1, dpi, q[p]["alto"], q[p + 1]["alto"])) for p in prs], leg(prs), 22, 18))], A("erro-1-paginas-que-acabam-antes.png"))
    # 2. comecos de texto mais altos
    prs = (6, 158)
    folha("Erro 2 — nas páginas em que começa um texto, ele saiu mais alto", "Páginas 7 (o índice) e 159 (no livro, 163), cada uma com a página de frente.",
          [(O, "no scan, a última linha das duas páginas está quase na mesma altura", AZUL, lado([aberta(fl(p), dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página da direita subiu: a seta mede quanto a última linha dela ficou acima da última linha da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(L.ed(p + 1, dpi), p + 1, dpi, q[p + 1]["pe"], q[p]["pe"])) for p in prs], leg(prs), 22, 18))], A("erro-2-comeco-de-texto.png"))
    # 1 e 2 de frente
    prs = (8, 42, 238)
    folha("Erros 1 e 2 juntos — uma página desceu e a de frente subiu", "Páginas 8 e 9, 42 e 43, 238 e 239 (no livro, 4 a mais): os piores casos do livro.",
          [(O, "no scan, o texto novo começa bem abaixo do cabeçalho da página da esquerda", AZUL, lado([aberta(fl(p), dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a da esquerda desceu 6 milímetros e a da direita subiu de 6 a 9: a distância entre as duas mudou mais de 1 centímetro", LARANJA,
            lado([frente(L.ed(p, dpi), L.ed(p + 1, dpi)) for p in prs], leg(prs), 22, 18))], A("erros-1-e-2-de-frente.png"))
    # 3. a p. 97
    dp = 84
    folha("Erro 3 — na página 97, o texto saiu mais alto", "Página 97 (no livro, 101), cortada à mão para guardar o carimbo da biblioteca, ao lado da 96.",
          [(O, "o carimbo está embaixo do texto, no espaço vazio; os dois cabeçalhos estão quase na mesma altura", AZUL, lado([aberta(fl(96), dp)], ["p. 96 e 97"], 22, 18)),
           (E, "a seta mede quanto o cabeçalho da 97 ficou acima do da 96", LARANJA,
            lado([frente(L.ed(96, dp), seta(L.ed(97, dp), 97, dp, q[97]["alto"], q[96]["alto"]))], ["p. 96 e 97"], 22, 18))], A("erro-3-pagina-97.png"))
    # 4. folhas divididas fora da dobra
    prs = (94, 100, 116)
    folha("Erro 4 — três folhas divididas fora da dobra: o texto saiu fora do lugar para o lado", "Páginas 94 e 95, 100 e 101, 116 e 117 (no livro, 4 a mais).",
          [(O, "a linha vermelha é onde o programa dividiu a folha; a dobra é o risco escuro em pé, falhado nestas folhas", AZUL, lado([aberta(fl(p), dpi, True) for p in prs], leg(prs), 22, 18)),
           (E, "a seta mede o branco entre o texto e a dobra; no resto do livro ele tem uns 2,5 cm na página da esquerda e 2,1 cm na da direita", LARANJA,
            lado([frente(dobra(L.ed(p, dpi), p, dpi, 204), dobra(L.ed(p + 1, dpi), p + 1, dpi, 204)) for p in prs], leg(prs), 22, 18))], A("erro-4-dividida-fora-da-dobra.png"))
    # 5. a p. 2 menor
    folha("Erro 5 — a página 2, em branco, saiu menor que as outras", "Página 2, ao lado da folha de rosto (página 3).",
          [(O, "no scan, as duas páginas têm o mesmo tamanho", AZUL, lado([aberta(fl(2), dpi)], ["p. 2 e 3"], 22, 18)),
           (E, "a página 2 ficou com 13,6 por 19,7 cm; todas as outras têm 15,4 por 21,5 cm", LARANJA, lado([frente(L.ed(2, dpi), L.ed(3, dpi))], ["p. 2 e 3"], 22, 18))], A("erro-5-pagina-2-menor.png"))
    # certo: as cortadas a mao
    prs = (58, 72, 97, 163)
    def saiu(n):
        s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * dpi); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    folha("Certo — as páginas cortadas à mão não perderam texto", "Quatro das 18: páginas 58, 72, 97 e 163 (no livro, 4 a mais). As 18 foram abertas assim, uma por uma.",
          [(O, "em vermelho, o que não foi para o PDF: a sombra da dobra, a faixa preta da beirada, as marcas do canto e os riscos soltos", AZUL, lado([saiu(n) for n in prs], [f"p. {n}" for n in prs], 22, 18)),
           (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, dpi)) for n in prs], [f"p. {n}" for n in prs], 22, 18))], A("certo-cortadas-a-mao.png"))
    # certo: folhas fotografadas duas vezes
    folha("Certo — das folhas fotografadas duas vezes, ficou a melhor", "Folhas 66 e 67, 118 e 119, 126 e 127 do scan (páginas 128 e 129, 230 e 231, 244 e 245).",
          [("TIRADAS (o scan)", "folha 66: uma faixa de letras espremidas de cima a baixo; 118: o fim das linhas espremido; 127: o fim das linhas da direita destruído", AZUL,
            lado([aberta(f, dpi) for f in (66, 118, 127)], ["folha 66", "folha 118", "folha 127"], 22, 18)),
           ("FICARAM (o scan)", "as mesmas páginas, inteiras", LARANJA, lado([aberta(f, dpi) for f in (67, 119, 126)], ["folha 67", "folha 119", "folha 126"], 22, 18))], A("certo-folhas-repetidas.png"))
    # escolha: a p. 58
    dp = 110; ped = lambda f, m: moldura(corte(render(L.o[f - 1], dp), m, dp))
    folha("Escolha de quem editou — a página 58 tem duas fotos, e nenhuma é perfeita", "Pedaço de cima da página 58 (no livro, 62), nas duas folhas do scan.",
          [("A QUE SAIU (folha 30)", "uma mancha preta tampa letras do título e da primeira linha; o começo das linhas está reto", AZUL, ped(30, (4, 48, 138, 105))),
           ("A QUE FICOU (folha 31)", "o começo das linhas sai curvo e espremido, mas todas as letras estão lá", LARANJA, ped(31, (4, 48, 138, 105)))], A("escolha-pagina-58.png"))
    # certo: os carimbos
    dp = 84; prs = (4, 97); lg = [f"p. {n}" for n in prs]
    folha("Certo — o carimbo e as escritas da biblioteca não cobrem texto", "Páginas 4 e 97 (no livro, a das edições e a 101).",
          [(O, "o carimbo e as escritas estão no espaço vazio", AZUL, lado([moldura(L.orig(n, dp)) for n in prs], lg, 22, 18)),
           (E, "saiu igual: nenhum texto coberto, nenhum pedaço do livro levado pelo corte", LARANJA, lado([moldura(L.ed(n, dp)) for n in prs], lg, 22, 18))], A("certo-carimbos.png"))
    # do scan: pedacos das paginas com defeito; (x0, y0, x1, y1) em mm no PDF
    dp = 90
    for so, arq, tit in (({30: (14, 60, 134, 105), 172: (14, 17, 131, 62), 81: (17, 20, 134, 65)}, "do-scan-1.png", "Páginas 30, 172 e 81 (no livro, 4 a mais)."),
                    ({233: (12, 62, 130, 116), 235: (17, 58, 134, 112), 243: (18, 2, 134, 56)}, "do-scan-2.png", "Páginas 233, 235 e 243 (no livro, 4 a mais).")):
        def ori(n, m):
            """O mesmo pedaco no scan, achado por semelhanca (so tons de cinza, sem girar)."""
            g = lambda im: cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY); o = L.orig(n, dp); c = corte(L.ed(n, dp), m, dp)
            o = ImageOps.expand(o, 40, "white"); _, _, _, (x, y) = cv2.minMaxLoc(cv2.matchTemplate(g(o), g(c), cv2.TM_CCOEFF_NORMED))
            return moldura(o.crop((x, y, x + c.width, y + c.height)))
        lg = [f"p. {n}" for n in so]
        folha("Do scan — o defeito já estava lá, e a edição não piorou", tit,
              [(O, "dobra no papel (30 e 172) e risco preto por cima do texto (81)" if 30 in so else "risco preto por cima do texto (233 e 235) e o alto da página falhado (243)", AZUL, lado([ori(n, m) for n, m in so.items()], lg, 20, 18)),
               (E, "igual ao scan: nenhuma letra a menos", LARANJA, lado([moldura(corte(L.ed(n, dp), m, dp)) for n, m in so.items()], lg, 20, 18))], A(arq))


if __name__ == "__main__":
    main(*sys.argv[1:4])
