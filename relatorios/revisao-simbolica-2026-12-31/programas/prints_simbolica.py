"""Os prints de "Tratado de simbólica", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_economia_2.py.
Uso: python prints_simbolica.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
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

    def seta(n, dpi, y0, y1, dentro=True):
        """A pagina do PDF com a seta em pe na margem de fora, de y0 a y1 (mm), e a medida ao lado (para dentro da pagina, ou para fora), tudo no branco."""
        im = L.ed(n, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); f = fonte(19); t = num(abs(y1 - y0))
        x = int((q[n]["dir"] + 6) * k) if n % 2 else int(25 * k)
        d.line([(x, y0 * k), (x, y1 * k)], fill=VERM, width=4)
        for y in (y0, y1): d.line([(x - 7, y * k), (x + 7, y * k)], fill=VERM, width=4)
        d.text((x + 11 if (n % 2 == 0) == dentro else x - f.getlength(t) - 11, (y0 + y1) / 2 * k - 14), t, fill=VERM, font=f); return im

    def dobra(n, dpi):
        """A pagina do PDF com a seta deitada no branco entre o texto e a dobra, no pe, abaixo da ultima linha."""
        im = L.ed(n, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(12); y = int(192.2 * k)
        v = q[n]["esq"] if n % 2 else w / k - q[n]["dir"]; a, b = (3, int(v * k)) if n % 2 else (int(w - v * k), w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 6), (x, y + 6)], fill=VERM, width=4)
        t = num(v); tw = f.getlength(t)
        d.text((b + 10, y - 8) if n % 2 else (a - tw - 10, y - 8), t, fill=VERM, font=f); return im

    def aberta(n, dpi, com_linha=False):
        """A folha do scan; com_linha desenha em vermelho onde ficou a linha da divisao."""
        im = render(L.o[onde(n)[0] - 1], dpi)
        if com_linha: x = int(linha[onde(n)[0] - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    leg = lambda prs: [f"p. {p} e {p + 1}" for p in prs]
    # 1. paginas que terminam antes, mais baixas
    dpi = 66; prs = (40, 158, 188)
    folha("Erro 1 — nas páginas que acabam antes do pé, o texto saiu mais baixo", "Páginas 41, 159 e 189 (no livro, 45, 163 e 193), cada uma com a página de frente.",
          [(O, "no scan, o cabeçalho das duas páginas está quase na mesma altura", AZUL, lado([aberta(p, dpi) for p in prs], leg(prs), 22, 18)),
           (E, "a página da direita desceu: a seta mede quanto o cabeçalho dela ficou abaixo do da vizinha", LARANJA,
            lado([frente(L.ed(p, dpi), seta(p + 1, dpi, q[p]["alto"], q[p + 1]["alto"])) for p in prs], leg(prs), 22, 18))], A("erro-1-paginas-que-acabam-antes.png"))
    # 2. comecos de artigo mais altos (a pagina do comeco e a aberta; a outra vai ate o pe)
    dpi = 76; prs = ((14, 14), (160, 160), (172, 173)); lg = leg([p for p, _ in prs])
    def no_pe(a, y0, y1):
        """A seta na margem de fora, da ultima linha desta pagina a da vizinha, e a medida abaixo de tudo, no branco do pe."""
        im = L.ed(a, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); f = fonte(16); x = int(8 * k) if a % 2 == 0 else im.width - int(8 * k); t = num(abs(y1 - y0))
        d.line([(x, y0 * k), (x, y1 * k)], fill=VERM, width=4)
        for y in (y0, y1): d.line([(x - 7, y * k), (x + 7, y * k)], fill=VERM, width=4)
        d.text((x + 12 if a % 2 == 0 else x - f.getlength(t) - 12, im.height - 25), t, fill=VERM, font=f); return im
    def com_seta(p, a):
        v = p + 1 if a == p else p; s = no_pe(a, q[a]["pe"], q[v]["pe"])
        return frente(s, L.ed(v, dpi)) if a == p else frente(L.ed(v, dpi), s)
    folha("Erro 2 — nas páginas em que começa um artigo, o texto saiu mais alto", "Páginas 14, 160 e 173 (no livro, 18, 164 e 177), cada uma com a página de frente.",
          [(O, "no scan, a última linha das duas páginas está quase na mesma altura", AZUL, lado([aberta(p, dpi) for p, _ in prs], lg, 22, 18)),
           (E, "a página do começo subiu: a seta mede quanto a última linha dela ficou acima da última linha da vizinha", LARANJA,
            lado([com_seta(*x) for x in prs], lg, 22, 18))], A("erro-2-comeco-de-artigo.png"))
    # certo: dividida fora da dobra, sem efeito
    prs = (86, 88, 228, 230); lg = [f"p. {p} e {p + 1}" + (": divididas na dobra" if p == 86 else "") for p in prs]; dp = 58
    folha("Aviso — folhas divididas fora da dobra, sem estrago neste livro", "Páginas 88, 89, 228, 229, 230 e 231 (no livro, 4 a mais), ao lado de duas divididas na dobra. A seta mede o branco entre o texto e a dobra.",
          [(O, "a linha vermelha é onde o programa dividiu: na primeira, junto da dobra; nas outras, cerca de 1 centímetro à direita dela", AZUL, lado([aberta(p, dp, True) for p in prs], lg, 20, 18)),
           (E, "o texto saiu quase no mesmo lugar em todas: a diferença é de uns 2 milímetros", LARANJA, lado([frente(dobra(p, dp), dobra(p + 1, dp)) for p in prs], lg, 20, 18))],
          A("aviso-dividida-fora-da-dobra.png"))
    # certo: as cortadas a mao
    dp = 72; prs = (31, 143, 150, 178)
    def saiu(n):
        s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, n), cv2.COLOR_BGR2RGB)); h = int(216 / 25.4 * dp); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    folha("Certo — as quatro páginas cortadas à mão não perderam texto", "Páginas 31, 143, 150 e 178 (no livro, 35, 147, 154 e 182).",
          [(O, "em vermelho, o que não foi para o PDF: a sombra da dobra, pintinhas e o risco do pé da 143", AZUL, lado([saiu(n) for n in prs], [f"p. {n}" for n in prs], 22, 18)),
           (E, "os textos saíram inteiros", LARANJA, lado([moldura(L.ed(n, dp)) for n in prs], [f"p. {n}" for n in prs], 22, 18))], A("certo-cortadas-a-mao.png"))
    # certo: as folhas tiradas
    dp = 66; f = lambda n: moldura(render(L.o[n - 1], dp))
    um = lambda n: moldura(L.ed(n, dp))
    folha("Certo — o que foi tirado do livro não fazia falta", "A metade esquerda da folha 1 do scan e a folha 72 inteira.",
          [(O, "a metade esquerda da folha 1 só tem sujeira; na folha 72, um papel cobre o fim da página da direita; a folha 73 é a mesma, com tudo", AZUL,
            lado([f(1), f(72), f(73)], ["folha 1", "folha 72 (tirada)", "folha 73 (ficou)"], 26, 18)),
           (E, "o título ficou, e as duas páginas da folha 73 estão inteiras", LARANJA, lado([um(1), frente(L.ed(142, dp), L.ed(143, dp))], ["p. 1", "p. 142 e 143 (no livro, 146 e 147)"], 26, 18))], A("certo-folhas-tiradas.png"))
    # do scan
    dp = 100; so = {2: (8, 22, 92, 62), 102: (8, 22, 92, 62), 139: (52, 160, 136, 200), 141: (52, 160, 136, 200)}
    se = {2: (3, 5, 87, 45), 102: (3, 5, 87, 45), 139: (34, 148.5, 118, 188.5), 141: (32.6, 144, 116.6, 184)}; lg = [f"p. {n}" for n in so]
    folha("Do scan — o risco da p. 2, o número da p. 102 e as linhas fracas das p. 139 e 141", "Pedaços das páginas 2, 102, 139 e 141 (no livro, 6, 106, 143 e 145).",
          [(O, "na 2, um risco em pé; na 102, o número da página quase apagado; na 139 e na 141, o fim das linhas falhado", AZUL, lado([moldura(corte(L.orig(n, dp), so[n], dp)) for n in so], lg, 20, 18)),
           (E, "saiu igual ao scan: nada se perdeu na edição", LARANJA, lado([moldura(corte(L.ed(n, dp), se[n], dp)) for n in so], lg, 20, 18))], A("do-scan-risco-numero-e-linhas-fracas.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
