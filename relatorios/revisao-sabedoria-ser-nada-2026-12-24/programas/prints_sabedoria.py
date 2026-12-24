"""Os prints dos erros do "A sabedoria do ser e do nada" no modelo do girar (faixa azul = original, faixa laranja =
editado, o que olhar em vermelho). Só lê os PDFs; grava em <saida>.
Uso: python prints_sabedoria.py <pasta com orig.pdf, v1.pdf, v2.pdf, metades.csv> <saida>
"""
import sys, os, csv
import fitz
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bloco_de_texto import tinta, bloco  # noqa: E402

AZUL, LARANJA, VERDE, VERM = (40, 90, 200), (230, 120, 20), (40, 150, 60), (220, 20, 20)


def fonte(t, negrito=True):
    return ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf" if negrito else r"C:\Windows\Fonts\segoeui.ttf", t)


def render(p, dpi, clip=None):
    pix = p.get_pixmap(dpi=dpi, alpha=False, clip=clip)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def emoldura(im, cor=(120, 120, 120), b=3):
    e = Image.new("RGB", (im.width + 2 * b, im.height + 2 * b), cor)
    e.paste(im, (b, b))
    return e


def faixa(titulo, frase, cor, conteudo, largura):
    f1, f2 = fonte(30), fonte(22, False)
    h = 90 + conteudo.height + 20
    t = Image.new("RGB", (largura, h), (255, 255, 255))
    d = ImageDraw.Draw(t)
    d.rectangle([0, 0, largura, 84], fill=cor)
    d.text((16, 6), titulo, fill=(255, 255, 255), font=f1)
    d.text((16, 46), frase, fill=(255, 255, 255), font=f2)
    t.paste(conteudo, ((largura - conteudo.width) // 2, 96))
    return t


def primeira_linha(a, mm):
    """Altura (mm) da primeira linha de texto: linha de pontos da faixa do meio (30% a 70% da largura) com pelo menos 8%
    de tinta, sem contar os 3% de cima (a beirada da foto). Serve igual para a metade do scan e para a página editada."""
    import numpy as np
    h, w = a.shape
    fx = a[:, int(w * .3):int(w * .7)].sum(1).astype(float)
    fx = np.convolve(fx, np.ones(3) / 3, "same")
    rows = np.where(fx >= 0.08 * (int(w * .7) - int(w * .3)))[0]
    rows = rows[rows > int(h * .03)]
    return rows[0] * mm if len(rows) else None


def junta_vertical(partes, cabecalho, sub):
    f1, f2 = fonte(34), fonte(22, False)
    W = int(max(max(p.width for p in partes), f1.getlength(cabecalho) + 40, f2.getlength(sub) + 40))
    H = 110 + sum(p.height + 10 for p in partes)
    t = Image.new("RGB", (W, H), (245, 245, 245))
    d = ImageDraw.Draw(t)
    d.text((16, 10), cabecalho, fill=(0, 0, 0), font=f1)
    d.text((16, 62), sub, fill=(60, 60, 60), font=f2)
    y = 110
    for p in partes:
        t.paste(p, ((W - p.width) // 2, y)); y += p.height + 10
    return t


def lado_a_lado(ims, rotulos, gap=30, f=None):
    f = f or fonte(22)
    W = sum(i.width for i in ims) + gap * (len(ims) - 1)
    H = max(i.height for i in ims) + 34
    t = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(t)
    x = 0
    for i, r in zip(ims, rotulos):
        d.text((x + 4, 2), r, fill=(0, 0, 0), font=f)
        t.paste(i, (x, 34)); x += i.width + gap
    return t


def print_brancas(pasta, saida):
    """Erro 1: as páginas em branco de outro tamanho, cada uma entre as vizinhas, na mesma escala."""
    dpi = 40
    casos = [("v1", 12, "Volume I"), ("v2", 44, "Volume II"), ("v2", 122, "Volume II"), ("v2", 176, "Volume II")]
    linhas = []
    for vol, n, nome in casos:
        d = fitz.open(os.path.join(pasta, vol + ".pdf"))
        ims, rot = [], []
        for k in (n - 1, n, n + 1):
            if k > d.page_count:
                continue
            im = emoldura(render(d[k - 1], dpi), VERM if k == n else (120, 120, 120), 4 if k == n else 2)
            ims.append(im)
            w, h = d[k - 1].rect.width / 72 * 25.4, d[k - 1].rect.height / 72 * 25.4
            rot.append(f"{'I' if vol == 'v1' else 'II'} p.{k} · {w/10:.1f} x {h/10:.1f}".replace(".", ",", 1)
                       .replace("p,", "p."))
        linhas.append(lado_a_lado(ims, rot, 60, fonte(16)))
    W = max(l.width for l in linhas)
    cont = Image.new("RGB", (W, sum(l.height + 20 for l in linhas)), (255, 255, 255))
    y = 0
    for l in linhas:
        cont.paste(l, (0, y)); y += l.height + 20
    fx = faixa("EDITADO (como sai no PDF)", "a página em branco (moldura vermelha) é de outro tamanho",
               LARANJA, cont, W + 40)
    junta_vertical([fx], "Erro 1 — páginas em branco de outro tamanho",
                   "Volume I p. 12; volume II p. 44, 122 e 176. Todas as outras páginas têm 13,9 x 19,8 cm."
                   ).save(os.path.join(saida, "erro-1-paginas-brancas-de-outro-tamanho.png"))


def metade_scan(o, cortes, folha, dpi):
    p = o[folha - 1]
    return render(p, dpi)


def print_par(pasta, saida, vol, pe, nome_arq, titulo, sub):
    """Erro 2: o livro aberto, original em cima, editado embaixo, linha vermelha na altura do texto da página da
    esquerda, círculo na primeira linha da página da direita."""
    dpi = 60
    desloc = 3 if vol == "v1" else 233
    folha = (pe + desloc + 1) // 2
    o = fitz.open(os.path.join(pasta, "orig.pdf"))
    d = fitz.open(os.path.join(pasta, vol + ".pdf"))
    mm = 25.4 / dpi
    # original: a folha inteira
    so = render(o[folha - 1], dpi)
    cortes = {int(r["folha"]): float(r["corte"]) for r in csv.DictReader(open(os.path.join(pasta, "metades.csv")))}
    r = o[folha - 1].rect
    c = r.x0 + r.width * cortes[folha]
    be = primeira_linha(tinta(o[folha - 1], fitz.Rect(r.x0, r.y0, c, r.y1), dpi, otsu=True), mm)
    bd = primeira_linha(tinta(o[folha - 1], fitz.Rect(c, r.y0, r.x1, r.y1), dpi, otsu=True), mm)
    dr = ImageDraw.Draw(so)
    y = int(be / mm)
    dr.line([(0, y), (so.width, y)], fill=VERM, width=3)
    xc = int((c - r.x0) / 72 * dpi)
    yd = int(bd / mm)
    dr.ellipse([xc + 20, yd - 25, xc + 260, yd + 25], outline=VERM, width=4)
    # editado: as duas páginas
    ie, idd = render(d[pe - 1], dpi), render(d[pe], dpi)
    ee, ed = primeira_linha(tinta(d[pe - 1], None, dpi), mm), primeira_linha(tinta(d[pe], None, dpi), mm)
    par = Image.new("RGB", (ie.width + idd.width + 12, max(ie.height, idd.height)), (150, 150, 150))
    par.paste(ie, (0, 0)); par.paste(idd, (ie.width + 12, 0))
    dp = ImageDraw.Draw(par)
    y = int(ee / mm)
    dp.line([(0, y), (par.width, y)], fill=VERM, width=3)
    yd = int(ed / mm)
    dp.ellipse([ie.width + 30, yd - 25, ie.width + 300, yd + 25], outline=VERM, width=4)
    dif = ed - ee
    W = max(so.width, par.width) + 40
    f1 = faixa(f"ORIGINAL (folha {folha} do scan)", "as duas páginas começam quase na mesma altura (linha vermelha)",
               AZUL, emoldura(so), W)
    f2 = faixa(f"EDITADO (p. {pe} e {pe + 1} do PDF)",
               f"a página da direita começa {abs(dif):.0f} mm {'abaixo' if dif > 0 else 'acima'} da da esquerda",
               LARANJA, emoldura(par), W)
    junta_vertical([f1, f2], titulo, sub).save(os.path.join(saida, nome_arq))


def print_salto(pasta, saida, vol, p1, nome_arq, titulo, sub):
    """Erro 3: dois pares seguidos do PDF, na mesma escala; linha vermelha no alto do texto do primeiro par."""
    dpi = 50
    mm = 25.4 / dpi
    d = fitz.open(os.path.join(pasta, vol + ".pdf"))
    ims = [render(d[k - 1], dpi) for k in (p1, p1 + 1, p1 + 2, p1 + 3)]
    b0 = (primeira_linha(tinta(d[p1 - 1], None, dpi), mm),)
    b2 = (primeira_linha(tinta(d[p1 + 1], None, dpi), mm),)
    gap = 12
    W = sum(i.width for i in ims) + gap * 2 + 60
    t = Image.new("RGB", (W, ims[0].height + 40), (255, 255, 255))
    dr = ImageDraw.Draw(t)
    x = 0
    for k, im in enumerate(ims):
        t.paste(emoldura(im, (120, 120, 120), 2), (x, 36))
        dr.text((x + 4, 4), f"p. {p1 + k}", fill=VERM if k >= 2 else (0, 0, 0), font=fonte(22))
        x += im.width + (gap if k % 2 == 0 else 60)
    y = 36 + 2 + int(b0[0] / mm)
    dr.line([(0, y), (W, y)], fill=VERM, width=3)
    y2 = 36 + 2 + int(b2[0] / mm)
    x2 = ims[0].width + gap + ims[1].width + 60
    dr.ellipse([x2 + 10, y2 - 20, x2 + 2 * ims[2].width + gap - 10, y2 + 20], outline=VERM, width=4)
    dif = b2[0] - b0[0]
    fx = faixa("EDITADO (dois pares seguidos, como o livro aberto)",
               f"virando a folha, o texto passa {abs(dif):.0f} mm mais {'baixo' if dif > 0 else 'alto'} (linha vermelha)",
               LARANJA, t, W + 40)
    junta_vertical([fx], titulo, sub).save(os.path.join(saida, nome_arq))


def print_fio(pasta, saida, casos, nome_arq):
    """Erro 4: tira de 4,5 cm da beirada onde está o risco (lado medido em medir_paginas.py: 'e' ou 'd'), ampliada."""
    dpi = 70
    ims, rot = [], []
    for vol, n, lado in casos:
        d = fitz.open(os.path.join(pasta, vol + ".pdf"))
        p = d[n - 1]; r = p.rect
        larg = 45 / 25.4 * 72
        lado_esq = lado == "e"
        clip = fitz.Rect(r.x0, r.y0, r.x0 + larg, r.y1) if lado_esq else fitz.Rect(r.x1 - larg, r.y0, r.x1, r.y1)
        ims.append(emoldura(render(p, dpi, clip), (120, 120, 120), 2))
        rot.append(f"{'I' if vol == 'v1' else 'II'} p.{n}" + (" (esq.)" if lado_esq else " (dir.)"))
    cont = lado_a_lado(ims, rot, 18, fonte(18))
    fx = faixa("EDITADO (tira de 4,5 cm da beirada onde está o risco, ampliada)",
               "o risco preto está nestas páginas, mas não na lista de quem editou; não encosta na letra",
               LARANJA, cont, cont.width + 40)
    junta_vertical([fx], "Erro 4 — o risco preto da beirada em páginas fora da lista",
                   "Exemplos com risco de 3 cm ou mais; no volume I há 61 páginas assim fora da lista, no volume II 23."
                   ).save(os.path.join(saida, nome_arq))


def main(pasta, saida):
    os.makedirs(saida, exist_ok=True)
    print_brancas(pasta, saida)
    print_par(pasta, saida, "v2", 80, "erro-2-par-desalinhado-vol2-p80-81.png",
              "Erro 2 — as duas páginas de frente em alturas diferentes",
              "Volume II, p. 80 e 81 (no livro, 84 e 85). Páginas cheias comuns; no original estão na mesma altura.")
    print_par(pasta, saida, "v1", 188, "erro-2-par-desalinhado-vol1-p188-189.png",
              "Erro 2 — as duas páginas de frente em alturas diferentes",
              "Volume I, p. 188 e 189 (no livro, 192 e 193). Páginas cheias comuns; no original estão na mesma altura.")
    print_salto(pasta, saida, "v2", 84, "erro-3-texto-sobe-de-um-par-para-o-outro-vol2-p84-87.png",
                "Erro 3 — o texto muda de altura de um par de páginas para o seguinte",
                "Volume II, p. 84 a 87 (no livro, 88 a 91). No livro impresso o texto fica no mesmo lugar em toda página.")
    print_fio(pasta, saida, [("v1", 1, "e"), ("v1", 15, "e"), ("v1", 49, "e"), ("v1", 69, "e"), ("v1", 200, "e"),
                             ("v2", 8, "e"), ("v2", 95, "d"), ("v2", 145, "d")], "erro-4-risco-fora-da-lista.png")


if __name__ == "__main__":
    main(*sys.argv[1:3])
