"""Os prints de "Teoria do conhecimento", no modelo do girar: faixa azul = original, faixa laranja = editado, o que olhar em vermelho.
So le os PDFs e o projeto guardado; grava em <saida>. As pecas de desenho estao em desenho_dos_prints.py; veio do prints_sociologia_etica.py.
Uso: python prints_teoria_conhecimento.py <pasta com o.pdf, e.pdf e lugar_papel.csv> <projeto.json> <saida>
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

    def dobra(n, dpi):
        """A pagina do PDF com a seta deitada no branco entre o texto e a dobra, no pe, abaixo da ultima linha."""
        im = L.ed(n, dpi); k = dpi / 25.4; d = ImageDraw.Draw(im); w = im.width; f = fonte(19); y = int(213 * k)
        v = q[n]["esq"] if n % 2 else w / k - q[n]["dir"]; a, b = (3, int(v * k)) if n % 2 else (int(w - v * k), w - 4)
        d.line([(a, y), (b, y)], fill=VERM, width=4)
        for x in (a, b): d.line([(x, y - 7), (x, y + 7)], fill=VERM, width=4)
        t = num(v); tw = f.getlength(t)
        d.text((b + 10, y - 14) if n % 2 else (a - tw - 10, y - 14), t, fill=VERM, font=f); return im

    def aberta(par, dpi, com_linha=False):
        """A folha do scan; com_linha desenha em vermelho onde ficou a linha da divisao."""
        im = render(L.o[par // 2 - 1], dpi)
        if com_linha: x = int(linha[par // 2 - 1] * im.width); ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill=VERM, width=3)
        return moldura(im)

    # 1. a linha da divisao caiu fora da dobra
    dpi = 66; T = "Erro 1 — a folha foi dividida fora da dobra, e o texto saiu do lugar"
    for arq, prs, sub, a, b in (
        ("erro-1-dividida-fora-da-dobra.png", (152, 150, 198), "Páginas 150, 151, 198 e 199 (no livro, 152, 153, 200 e 201), ao lado de duas certas. A seta mede o branco entre o texto e a dobra.",
         "a linha vermelha é onde o programa dividiu: na certa, em cima da sombra da dobra; nas outras, 1,2 centímetro à direita dela", "a página da esquerda foi para fora; a da direita ficou mais perto da dobra"),
        ("erro-1-as-outras-paginas.png", (152, 246, 222), "Páginas 246, 247 e 222 (no livro, 248, 249 e 224), ao lado de duas certas. A seta mede o branco entre o texto e a dobra.",
         "nestas a linha vermelha caiu à esquerda da dobra: 1,1 centímetro na folha do meio e 0,3 na última", "as p. 246 e 222 ficaram mais perto da dobra; a 247 foi para fora; a 223 está certa")):
        leg = [f"p. {p} e {p + 1}" + (": certas" if p == 152 else "") for p in prs]
        folha(T, sub, [(O, a, AZUL, lado([aberta(p, dpi, True) for p in prs], leg, 22, 18)),
                       (E, b, LARANJA, lado([frente(dobra(p, dpi), dobra(p + 1, dpi)) for p in prs], leg, 22, 18))], A(arq))
    # 2. em branco menores
    dpi = 72; ims = []; prs = (32, 160); leg = [f"p. {p} e {p + 1}" for p in prs]
    for p in prs:
        im = frente(L.ed(p, dpi), L.ed(p + 1, dpi)); b = L.ed(p, dpi); d = ImageDraw.Draw(im); x = b.width // 2
        d.line([(x, b.height + 8), (x, im.height - 4)], fill=VERM, width=4); d.text((x + 12, (b.height + im.height) // 2 - 12), "faltam 3,3 cm", fill=VERM, font=fonte(20)); ims.append(im)
    folha("Erro 2 — quinze páginas em branco menores do que as outras", "Páginas 32 e 160 (no livro, 34 e 162), cada uma com a página de frente.",
          [(O, "no scan, as duas páginas da folha são do mesmo tamanho", AZUL, lado([aberta(p, dpi) for p in prs], leg, 30, 18)),
           (E, "a página em branco saiu 3,3 centímetros mais baixa e 2,2 mais estreita", LARANJA, lado(ims, leg, 30, 18))], A("erro-2-em-branco-menores.png"))
    # 3. a folha dividida a mao
    dpi = 66; s = Image.fromarray(cv2.cvtColor(sumido(L.o, L.e, 231), cv2.COLOR_BGR2RGB)); h = L.ed(231, dpi).height; s = s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    folha("Certo — a folha dividida à mão, com o título CRITÈRIOLOGIA", "Página 231 (no livro, 233).",
          [(O, "a linha vermelha é onde quem editou dividiu a folha: em cima da dobra", AZUL, lado([aberta(230, dpi, True)], ["p. 230 e 231"], 26, 18)),
           (E, "o título saiu inteiro; em vermelho, à direita, o que não foi para o PDF: só a sombra da dobra", LARANJA,
            lado([moldura(L.ed(231, dpi)), s], ["p. 231", "p. 231: o que saiu"], 40, 18))], A("certo-dividida-a-mao.png"))
    # 4. do scan
    dpi = 105; so = {177: (28, 24, 128, 74), 187: (28, 24, 128, 74), 240: (10, 24, 110, 74)}; leg = [f"p. {n}" for n in so]
    se = {n: (20, 30, 120, 80) for n in so}
    folha("Do scan — letras falhadas", "Pedaços das páginas 177, 187 e 240 (no livro, 179, 189 e 242).",
          [(O, "o começo das linhas, ou a página toda, já vem falhado", AZUL, lado([moldura(corte(L.orig(n, dpi), so[n], dpi)) for n in so], leg, 22, 18)),
           (E, "as letras saíram iguais ao scan: nada se perdeu na edição", LARANJA, lado([moldura(corte(L.ed(n, dpi), se[n], dpi)) for n in so], leg, 22, 18))], A("do-scan-letras-falhadas.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
