"""Monta os prints dos erros (copiado do revisor do tomo 3 e ajustado para o tomo 2: número do livro = N + 6) no modelo do girar: faixa azul = o scan (as duas metades de onde saíram as duas
páginas que ficam de frente uma para a outra no livro aberto), faixa laranja = as mesmas duas páginas no PDF editado,
na mesma escala. Uma linha vermelha atravessa cada par na altura da página cheia (o cabeçalho, ou a última linha), e um
círculo vermelho marca o que saiu do lugar. Página N do PDF = metade N+1 do scan; número do livro = N + DESLOC.
Só lê os PDFs; grava só na pasta prints/ da revisão.
Uso: python prints_dos_erros.py <original.pdf> <editado.pdf> <pasta prints>
"""
import sys
from pathlib import Path
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

DPI = 80
DESLOC = 6  # tomo 2: número impresso = página do PDF + 6 (no tomo 3 era + 4)
AZUL, LARANJA, VERMELHO = (40, 90, 200), (230, 120, 20), (220, 0, 0)


def fonte(t, negrito=False):
    nome = r"C:\Windows\Fonts\segoeuib.ttf" if negrito else r"C:\Windows\Fonts\segoeui.ttf"
    try:
        return ImageFont.truetype(nome, t)
    except OSError:
        return ImageFont.load_default()


def img(doc, i):
    p = doc[i].get_pixmap(dpi=DPI, alpha=False)
    return Image.frombytes("RGB", (p.width, p.height), p.samples)


def metade(od, n):
    h = n + 1
    im = img(od, (h + 1) // 2 - 1)
    w = im.width // 2
    return im.crop((0, 0, w, im.height)) if h % 2 == 1 else im.crop((w, 0, im.width, im.height))


def linhas(im, faixa=(0.0, 1.0)):
    """(primeira linha: topo, base, x0, x1), (última linha: topo, base) da tinta, na faixa horizontal dada."""
    a = np.asarray(im.convert("L")) < 128
    x0, x1 = int(a.shape[1] * faixa[0]), int(a.shape[1] * faixa[1])
    b = a[:, x0:x1]
    rows = np.where(b.sum(1) >= 2)[0]
    t = rows[0]
    e = t
    while e + 1 < len(b) and b[e + 1].sum() >= 1:
        e += 1
    cols = np.where(b[t:e + 1].sum(0) >= 1)[0]
    u = rows[-1]
    s = u
    while s - 1 >= 0 and b[s - 1].sum() >= 1:
        s -= 1
    return (t, e, cols[0] + x0, cols[-1] + x0), (s, u)


def par(imgs, nomes, cor, titulo, frase, guia, circulos, faixa):
    """Uma faixa: título colorido, frase, e as duas páginas lado a lado, com a linha-guia e os círculos."""
    gap = 24
    w = sum(i.width for i in imgs) + gap * 3
    hpag = max(i.height for i in imgs)
    tela = Image.new("RGB", (w, 92 + 26 + hpag + 12), "white")
    d = ImageDraw.Draw(tela)
    d.rectangle((0, 0, w, 52), fill=cor)
    d.text((12, 6), titulo, fill="white", font=fonte(30, True))
    d.text((12, 58), frase, fill=(20, 20, 20), font=fonte(20))
    x = gap
    origens = []
    for im, nome in zip(imgs, nomes):
        d.text((x, 92), nome, fill=VERMELHO if nome.endswith("*") else (20, 20, 20), font=fonte(20, True))
        tela.paste(im, (x, 118))
        d.rectangle((x - 1, 117, x + im.width, 118 + im.height), outline=(150, 150, 150))
        origens.append(x)
        x += im.width + gap
    if guia is not None:
        y = 118 + guia
        for xx in range(gap // 2, w - gap // 2, 14):
            d.line((xx, y, xx + 7, y), fill=VERMELHO, width=2)
    for k, (yt, yb, x0, x1) in circulos:
        ox = origens[k]
        d.ellipse((ox + x0 - 14, 118 + yt - 12, ox + x1 + 14, 118 + yb + 12), outline=VERMELHO, width=4)
    return tela


def montar(od, ed, n_esq, n_dir, modo, titulo, linha, frase_az, frase_lr, saida):
    so = [metade(od, n_esq), metade(od, n_dir)]
    se = [img(ed, n_esq - 1), img(ed, n_dir - 1)]
    nomes = [f"página {n_esq + DESLOC}", f"página {n_dir + DESLOC}"]
    # no scan, a faixa do meio evita a sombra da lombada e a beirada
    lo = [linhas(i, (0.17, 0.86)) for i in so]
    le = [linhas(i) for i in se]
    if modo == "cabecalho":
        cheia = 0 if le[0][0][0] < le[1][0][0] else 1  # a página cheia: o cabeçalho no lugar certo no editado
        curta = 1 - cheia
        g_o, g_e = lo[cheia][0][0], le[cheia][0][0]
        circ_e = [(curta, le[curta][0])]
        circ_o = [(curta, lo[curta][0])]
    else:  # "ultima": a última linha da abertura de capítulo
        cheia = 0 if le[0][1][1] > le[1][1][1] else 1
        curta = 1 - cheia
        g_o, g_e = lo[cheia][1][1], le[cheia][1][1]
        s, u = le[curta][1]
        a = np.asarray(se[curta].convert("L")) < 128
        cols = np.where(a[s:u + 1].sum(0) >= 1)[0]
        circ_e = [(curta, (s, u, cols[0], cols[-1]))]
        s2, u2 = lo[curta][1]
        a2 = np.asarray(so[curta].convert("L")) < 128
        w2 = a2.shape[1]
        c2 = np.where(a2[s2:u2 + 1, int(w2 * .17):int(w2 * .86)].sum(0) >= 1)[0] + int(w2 * .17)
        circ_o = [(curta, (s2, u2, c2[0], c2[-1]))]
    nomes_e = list(nomes)
    nomes_e[curta] += " *"
    f_az = par(so, nomes, AZUL, "ORIGINAL — o scan", frase_az, g_o, circ_o, None)
    f_lr = par(se, nomes_e, LARANJA, "EDITADO — o PDF gravado", frase_lr, g_e, circ_e, None)
    w = max(f_az.width, f_lr.width)
    topo = 100
    tela = Image.new("RGB", (w, topo + f_az.height + 16 + f_lr.height), "white")
    d = ImageDraw.Draw(tela)
    d.text((12, 6), titulo, fill=(20, 20, 20), font=fonte(26, True))
    for k, parte in enumerate(linha.split("\n")):
        d.text((12, 42 + 24 * k), parte, fill=(60, 60, 60), font=fonte(18))
    tela.paste(f_az, (0, topo))
    tela.paste(f_lr, (0, topo + f_az.height + 16))
    tela.save(saida)
    print(saida, tela.size)


def main(orig, edit, pasta):
    od, ed = fitz.open(orig), fitz.open(edit)
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    cam = "Caminho: dividida, endireitada, cortada seguindo o conteúdo, Preto e branco, Margens iguais."
    montar(od, ed, 90, 91, "cabecalho",
           "Erro 1 — o cabeçalho desce na página curta (páginas 96 e 97)",
           "Filosofia Concreta, tomo 2, livro aberto nas páginas 96 e 97.\n" + cam,
           "No scan, o cabeçalho das duas páginas fica na mesma altura (linha vermelha).",
           "No PDF, o cabeçalho da página 97 (curta, fim de capítulo) fica 2,7 cm abaixo da linha.",
           pasta / "erro-1-cabecalho-mais-baixo-p96-97.png")
    montar(od, ed, 200, 201, "cabecalho",
           "Erro 1 — o cabeçalho desce na página curta (páginas 206 e 207)",
           "Filosofia Concreta, tomo 2, livro aberto nas páginas 206 e 207.\n" + cam,
           "No scan, o cabeçalho das duas páginas fica na mesma altura (linha vermelha).",
           "No PDF, o cabeçalho da página 207 (curta, fim de capítulo) fica 2,7 cm abaixo da linha.",
           pasta / "erro-1-cabecalho-mais-baixo-p206-207.png")
    montar(od, ed, 20, 21, "ultima",
           "Erro 2 — na abertura de capítulo, o texto sobe (páginas 26 e 27)",
           "Filosofia Concreta, tomo 2, livro aberto nas páginas 26 e 27.\n" + cam,
           "No scan, as duas páginas acabam na mesma altura (linha vermelha).",
           "No PDF, a última linha da página 26 (abertura) acaba 1,7 cm acima da linha.",
           pasta / "erro-2-abertura-mais-alta-p26-27.png")


if __name__ == "__main__":
    main(*sys.argv[1:4])
