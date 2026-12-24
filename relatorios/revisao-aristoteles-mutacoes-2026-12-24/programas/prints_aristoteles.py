"""Monta os prints dos erros do "Aristóteles e as mutações" no modelo do girar: uma faixa por situação (azul = o scan,
laranja = a versão com o fio, verde = a versão fio tirado à mão), as mesmas páginas na mesma ordem em todas as faixas,
o nome de cada página em cima (em vermelho a que tem o erro), uma linha vermelha tracejada quando a altura importa e um
círculo vermelho no que olhar. Página N do PDF = metade N+1 do scan. Só lê os PDFs; grava só na pasta prints/.

Uso: python prints_aristoteles.py <original.pdf> <com_fio.pdf> <fio_tirado.pdf> <pasta_prints>
"""
import sys
from pathlib import Path

import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AZUL, LARANJA, VERDE, VERMELHO = (40, 90, 200), (230, 120, 20), (30, 150, 60), (220, 0, 0)
MM_DPI = 25.4


def fonte(t, negrito=False):
    nome = r"C:\Windows\Fonts\segoeuib.ttf" if negrito else r"C:\Windows\Fonts\segoeui.ttf"
    try:
        return ImageFont.truetype(nome, t)
    except OSError:
        return ImageFont.load_default()


def pag(doc, n, dpi):
    p = doc[n - 1].get_pixmap(dpi=dpi, alpha=False)
    return Image.frombytes("RGB", (p.width, p.height), p.samples)


def metade(od, n, dpi):
    h = n + 1
    im = pag(od, (h + 1) // 2, dpi)
    w = im.width // 2
    return im.crop((0, 0, w, im.height)) if h % 2 == 1 else im.crop((w, 0, im.width, im.height))


def primeira_linha(im):
    a = np.asarray(im.convert("L")) < 128
    w = a.shape[1]
    lin = np.where(a[:, int(w * .25):int(w * .75)].sum(1) >= 2)[0]
    return int(lin[0]) if len(lin) else None


def faixa(imgs, nomes, marcadas, cor, titulo, frase, guia=None, circulos=()):
    """imgs: imagens; marcadas: índices com nome em vermelho; circulos: (índice, (x0, y0, x1, y1)) em pontos da imagem."""
    gap = 22
    w = sum(i.width for i in imgs) + gap * (len(imgs) + 1)
    hp = max(i.height for i in imgs)
    tela = Image.new("RGB", (max(w, 900), 52 + 34 + 30 + hp + 14), "white")
    d = ImageDraw.Draw(tela)
    d.rectangle((0, 0, tela.width, 50), fill=cor)
    d.text((12, 6), titulo, fill="white", font=fonte(28, True))
    d.text((12, 56), frase, fill=(20, 20, 20), font=fonte(19))
    x = gap
    ys = 52 + 34 + 30
    for k, (im, nome) in enumerate(zip(imgs, nomes)):
        d.text((x, ys - 28), nome, fill=VERMELHO if k in marcadas else (20, 20, 20), font=fonte(19, True))
        tela.paste(im, (x, ys))
        d.rectangle((x - 1, ys - 1, x + im.width, ys + im.height), outline=(150, 150, 150))
        for kk, (x0, y0, x1, y1) in circulos:
            if kk == k:
                if x0 < 0 and y0 < 0 and x1 > im.width and y1 > im.height:
                    d.rectangle((x + x0, ys + y0, x + x1, ys + y1), outline=VERMELHO, width=4)
                else:
                    d.ellipse((x + x0, ys + y0, x + x1, ys + y1), outline=VERMELHO, width=4)
        x += im.width + gap
    if guia is not None:
        for xx in range(gap // 2, x - gap // 2, 14):
            d.line((xx, ys + guia, xx + 7, ys + guia), fill=VERMELHO, width=2)
    return tela


def juntar(titulo, linhas, faixas, saida):
    import textwrap
    w = max(f.width for f in faixas)
    # quebra as linhas para caber na largura (frase cortada na beirada já aconteceu no tomo 2)
    linhas = [p for l in linhas for p in textwrap.wrap(l, max(40, w // 9))]
    topo = 46 + 24 * len(linhas) + 10
    h = topo + sum(f.height + 14 for f in faixas)
    tela = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(tela)
    d.text((12, 6), titulo, fill=(20, 20, 20), font=fonte(26, True))
    for k, l in enumerate(linhas):
        d.text((12, 44 + 24 * k), l, fill=(60, 60, 60), font=fonte(18))
    y = topo
    for f in faixas:
        tela.paste(f, (0, y))
        y += f.height + 14
    tela.save(saida)
    print(saida, tela.size)


CAM = ("Caminho: dividida, endireitada, cortada seguindo o conteúdo, borda preta do scanner cortada fora, "
       "Preto e branco, Margens iguais.")


def erro_repetidas(od, ed, pasta):
    dpi = 60
    ps = [60, 61, 62, 63, 64, 65]
    nomes = [f"PDF {n}" for n in ps]
    # o alto de cada página, com o número impresso
    def alto(im):
        return im.crop((0, int(im.height * 0.06), im.width, int(im.height * 0.30)))
    imgs = [alto(pag(ed, n, dpi)) for n in ps]
    h = imgs[0].height
    circ = [(k, (-9, -7, imgs[k].width + 9, h + 7)) for k in (2, 3)]
    f1 = faixa(imgs, nomes, {2, 3}, LARANJA, "EDITADO (as duas versões são iguais aqui)",
               "As páginas 62 e 63 do PDF repetem as 60 e 61: o livro aberto nas p. 60 e 61 aparece duas vezes.",
               circulos=circ)
    sc = [alto(metade(od, n, dpi)) for n in ps]
    f0 = faixa(sc, [f"scan, folha {(n + 2) // 2}" if n % 2 == 0 else "" for n in ps], {2, 3}, AZUL,
               "ORIGINAL — o scan",
               "O próprio scan tem a folha 32 igual à folha 31 (fotografada duas vezes).")
    juntar("Erro 1 — páginas repetidas (exemplo: livro p. 60 e 61)",
           ["Aristóteles e as mutações, PDF p. 60 a 65 (no livro, 60, 61, 60, 61, 62, 63). " + CAM,
            "O mesmo acontece em PDF 66–67 (= 64–65), 88–89 (= 86–87) e 4–5 (= 2–3)."],
           [f0, f1], pasta / "erro-1-paginas-repetidas.png")


def erro_fio_fora(od, ed, fio, pasta):
    dpi = 75
    ps = [76, 97, 100, 104, 118, 136, 160]
    lados = {76: "d", 97: "e", 100: "d", 104: "d", 118: "d", 136: "d", 160: "d"}
    larg = int(45 / MM_DPI * dpi)  # uma tira de 45 mm do lado da lombada

    def tira(im, lado):
        return im.crop((im.width - larg, 0, im.width, im.height)) if lado == "d" else im.crop((0, 0, larg, im.height))

    imgs = [tira(pag(fio, n, dpi), lados[n]) for n in ps]
    circ = []
    for k, n in enumerate(ps):
        w, h = imgs[k].size
        circ.append((k, (-6, -6, w + 6, h + 6)))
    f1 = faixa(imgs, [f"PDF {n}" for n in ps], set(range(len(ps))), VERDE,
               "VERSÃO FIO TIRADO À MÃO (tira de 4,5 cm da beirada)",
               "O fio continua nestas páginas, fora das 31 acertadas à mão. Na versão com o fio é igual.",
               circulos=circ)
    sc = []
    for n in ps:
        m = metade(od, n, dpi)
        # no scan, a sombra da lombada fica no lado de dentro da metade
        sc.append(tira(m, lados[n]))
    f0 = faixa(sc, ["scan" for n in ps], set(), AZUL, "ORIGINAL — o scan (o mesmo lado)",
               "No scan, a sombra preta larga da lombada fica desse lado.")
    juntar("Erro 2 — o fio da lombada ficou em mais 14 páginas, fora das 31 anotadas",
           ["Aristóteles e as mutações, PDF p. 76, 97, 100, 104, 118, 136 e 160 (mais 1, 84, 88, 132, 135, 144, 166). "
            + CAM],
           [f0, f1], pasta / "erro-2-fio-fora-das-31.png")


def erro_texto_sobe(od, ed, fio, pasta, esq, dir_, sobe, nome):
    dpi = 45
    ps = [esq, dir_]
    a = [pag(ed, n, dpi) for n in ps]
    b = [pag(fio, n, dpi) for n in ps]
    s = [metade(od, n, dpi) for n in ps]
    k = ps.index(sobe)
    outra = 1 - k
    g_a, g_b, g_s = primeira_linha(a[outra]), primeira_linha(b[outra]), primeira_linha(s[outra])
    ya, yb = primeira_linha(a[k]), primeira_linha(b[k])
    w = a[k].width
    nomes = [f"livro p. {n - 6}" for n in ps]
    f0 = faixa(s, nomes, set(), AZUL, "ORIGINAL — o scan",
               "No livro, o cabeçalho das duas páginas fica na mesma altura (linha vermelha).", guia=g_s)
    f1 = faixa(a, nomes, {k}, LARANJA, "VERSÃO COM O FIO",
               f"O fio vai até o alto da p. {sobe - 6}, e o texto dela sobe uns 1,3 cm.", guia=g_a,
               circulos=[(k, (10, ya - 12, w - 10, ya + 22))])
    f2 = faixa(b, nomes, set(), VERDE, "VERSÃO FIO TIRADO À MÃO",
               "Sem o fio, o cabeçalho volta para a altura da outra página.", guia=g_b)
    juntar("Erro 3 (só com o fio) — o texto sobe junto com o fio",
           [f"Aristóteles e as mutações, livro aberto nas p. {esq - 6} e {dir_ - 6} (PDF {esq} e {dir_}). " + CAM],
           [f0, f1, f2], pasta / f"erro-3-texto-sobe-com-o-fio-{nome}.png")


def erro_curta_sobe(od, ed, pasta, esq, dir_, curta):
    dpi = 45
    ps = [esq, dir_]
    a = [pag(ed, n, dpi) for n in ps]
    s = [metade(od, n, dpi) for n in ps]
    k = ps.index(curta)
    outra = 1 - k
    ya = primeira_linha(a[k])
    w = a[k].width
    nomes = [f"livro p. {n - 6}" for n in ps]
    f0 = faixa(s, nomes, set(), AZUL, "ORIGINAL — o scan",
               "No livro, o cabeçalho das duas páginas fica na mesma altura (linha vermelha).",
               guia=primeira_linha(s[outra]))
    f1 = faixa(a, nomes, {k}, LARANJA, "EDITADO (as duas versões são iguais aqui)",
               f"O cabeçalho da p. {curta - 6} (curta, fim de capítulo) fica uns 4 mm acima da linha.",
               guia=primeira_linha(a[outra]), circulos=[(k, (10, ya - 12, w - 10, ya + 22))])
    juntar(f"Erro 4 (pequeno) — a página curta sobe uns 4 mm",
           [f"Aristóteles e as mutações, livro aberto nas p. {esq - 6} e {dir_ - 6} (PDF {esq} e {dir_}). " + CAM],
           [f0, f1], pasta / f"erro-4-pagina-curta-sobe-p{esq - 6}-{dir_ - 6}.png")


def erro_branca_menor(ed, pasta):
    dpi = 35
    ps = [9, 10, 11]
    imgs = [pag(ed, n, dpi) for n in ps]
    w, h = imgs[1].size
    f1 = faixa(imgs, [f"PDF {n}" for n in ps], {1}, LARANJA, "EDITADO (as duas versões são iguais aqui)",
               "A p. 10, deixada em branco, sai 1,7 cm mais estreita e 1,7 cm mais baixa que as outras.",
               guia=imgs[0].height - 1, circulos=[(1, (-8, -8, w + 8, h + 8))])
    juntar("Erro 5 — a página em branco 10 sai menor",
           ["Aristóteles e as mutações, PDF p. 9 (índice), 10 (em branco) e 11 (Introdução), na mesma escala.",
            "Tamanhos: p. 10 = 14,6 x 21,5 cm; as outras = 16,3 x 23,2 cm."],
           [f1], pasta / "erro-5-pagina-branca-menor.png")


def comparacao_31(od, ed, fio, pasta):
    dpi = 40
    ps = [40, 158, 172]
    a = [pag(ed, n, dpi) for n in ps]
    b = [pag(fio, n, dpi) for n in ps]
    s = [metade(od, n, dpi) for n in ps]
    nomes = [f"PDF {n} (livro {n if n < 62 else n - 6})" for n in ps]
    f0 = faixa(s, nomes, set(), AZUL, "ORIGINAL — o scan", "A sombra preta da lombada, larga, no scan.")
    f1 = faixa(a, nomes, set(), LARANJA, "VERSÃO COM O FIO", "Sobra um fio preto fino na beirada do lado da lombada.")
    f2 = faixa(b, nomes, set(), VERDE, "VERSÃO FIO TIRADO À MÃO",
               "O fio saiu; texto, cabeçalho, número e notas ficaram inteiros; a página tem o mesmo tamanho.")
    juntar("As 31 páginas acertadas à mão — exemplo (PDF 40, 158 e 172)",
           ["Aristóteles e as mutações. " + CAM],
           [f0, f1, f2], pasta / "comparacao-das-31-paginas.png")


def main(o, a, b, pasta):
    od, ed, fio = fitz.open(o), fitz.open(a), fitz.open(b)
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    erro_repetidas(od, ed, pasta)
    erro_fio_fora(od, ed, fio, pasta)
    erro_texto_sobe(od, ed, fio, pasta, 100, 101, 101, "p94-95")
    erro_curta_sobe(od, ed, pasta, 104, 105, 105)
    erro_branca_menor(ed, pasta)
    comparacao_31(od, ed, fio, pasta)


if __name__ == "__main__":
    main(*sys.argv[1:5])
