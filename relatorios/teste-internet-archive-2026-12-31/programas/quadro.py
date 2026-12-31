"""Monta as imagens que o Samuel vê, uma por página, no modelo do girar: três colunas com cor e título (azul "COMO VEIO", laranja
"COMO SAI HOJE", verde "COM A FERRAMENTA DO INTERNET ARCHIVE"), a página inteira em cima e o pior pedaço de perto embaixo.

    python quadro.py rascunho <nome> [...]   as três versões na mesma escala, em _tmp (para olhar e escolher o pedaço)
    python quadro.py quadros [<arquivo> ...]  os quadros finais, de quadros.json, em prints/

O mesmo pedaço da página é achado nas três versões por casamento de imagem (o original é a régua): as versões de saída estão
cortadas e endireitadas, então o lugar muda um pouco. Só lê os PDFs; não muda nada da imagem além do tamanho."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lugares as L  # noqa: E402

import cv2  # noqa: E402
import fitz  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

AZUL, LARANJA, VERDE, VERMELHO = (31, 78, 160), (196, 98, 16), (28, 120, 60), (200, 20, 20)


def fonte(t: int, negrito: bool = False):
    return ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf" if negrito else r"C:\Windows\Fonts\segoeui.ttf", t)


def pagina_do_pdf(caminho: Path, n: int = 0) -> np.ndarray:
    """A imagem que está dentro do PDF de saída (uma por página), em RGB, sem reamostrar."""
    with fitz.open(caminho) as d:
        x = d[n].get_images()[0][0]
        pix = fitz.Pixmap(d, x)
        if pix.colorspace is None or pix.colorspace.n != 3:
            pix = fitz.Pixmap(fitz.csRGB, pix)
        return np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[:, :, :3].copy()


def original(nome: str) -> np.ndarray:
    return np.array(Image.open(L.TESTE / "imagens" / f"{nome}.png").convert("RGB"))


def rascunho(nome: str) -> None:
    L.RASCUNHO.mkdir(exist_ok=True)
    Image.fromarray(original(nome)).save(L.RASCUNHO / f"{nome}-1original.png")
    for sufixo, arq in (("2hoje", f"{nome}-hoje.pdf"), ("3ia", f"{nome}-ia-final.pdf")):
        c = L.SAIDAS / arq
        if c.exists():
            with fitz.open(c) as d:
                n = d.page_count
            for i in range(n):
                Image.fromarray(pagina_do_pdf(c, i)).save(L.RASCUNHO / f"{nome}-{sufixo}{'-' + str(i + 1) if n > 1 else ''}.png")


def lugar(de: np.ndarray, para: np.ndarray) -> np.ndarray:
    """A conta 2x3 (giro, tamanho e deslocamento) que leva um ponto da foto original à página de saída, por pontos iguais nas duas."""
    def pequena(a):
        f = 1600 / max(a.shape[:2])
        return cv2.resize(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), None, fx=f, fy=f, interpolation=cv2.INTER_AREA), f
    (a, fa), (b, fb) = pequena(de), pequena(para)
    sift = cv2.SIFT_create(6000)
    ka, da = sift.detectAndCompute(a, None)
    kb, db = sift.detectAndCompute(b, None)
    pares = [m for m, n in cv2.BFMatcher().knnMatch(da, db, k=2) if m.distance < 0.75 * n.distance]
    m, bons = cv2.estimateAffinePartial2D(np.float32([ka[x.queryIdx].pt for x in pares]), np.float32([kb[x.trainIdx].pt for x in pares]),
                                          ransacReprojThreshold=4)
    if m is None or int(bons.sum()) < 25:
        raise SystemExit(f"o pedaço não foi achado ({len(pares)} pontos iguais)")
    m[:, :2] *= fa / fb
    m[:, 2] /= fb
    return m


def pedaco(img: np.ndarray, m: np.ndarray, caixa, marcas, largura: int) -> Image.Image:
    """O mesmo pedaço (caixa em pontos do original) na imagem `img`, com as marcas em vermelho."""
    def leva(c):
        q = np.array([[c[0], c[1], 1], [c[2], c[1], 1], [c[0], c[3], 1], [c[2], c[3], 1]]) @ m.T
        return [*q.min(0), *q.max(0)]
    x0, y0, x1, y1 = (int(v) for v in leva(caixa))
    im = Image.new("RGB", (x1 - x0, y1 - y0), "white")
    im.paste(Image.fromarray(img), (-x0, -y0))
    f = largura / im.width
    im = im.resize((largura, round(im.height * f)), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for c in marcas:
        a, b, e, g = leva(c)
        d.ellipse(((a - x0) * f - 8, (b - y0) * f - 8, (e - x0) * f + 8, (g - y0) * f + 8), outline=VERMELHO, width=5)
    return im


def escrever(d, xy, texto: str, f, cor, largura: int) -> int:
    """Escreve quebrando a linha; devolve a altura usada."""
    linha, y = "", xy[1]
    for palavra in texto.split() + [None]:
        teste = f"{linha} {palavra}".strip()
        if palavra is None or d.textlength(teste, f) > largura:
            d.text((xy[0], y), linha, font=f, fill=cor)
            y += round(f.size * 1.3)
            linha = palavra or ""
        else:
            linha = teste
    return y - xy[1]


def quadro(q: dict) -> None:
    """Um quadro. `q`: arquivo, nome, titulo, caminho, colunas [[cor, título, frase, pdf ou "", página]], metade [x0, x1], caixa e
    marcas (frações da foto original)."""
    foto = original(q["nome"])
    h, w = foto.shape[:2]
    pontos = lambda c: [c[0] * w, c[1] * h, c[2] * w, c[3] * h]  # noqa: E731
    cl, vao = 780, 24
    larg = len(q["colunas"]) * (cl + vao) + vao
    tela = Image.new("RGB", (larg, 6000), "white")
    d = ImageDraw.Draw(tela)
    y = 20 + escrever(d, (vao, 20), q["titulo"], fonte(40, True), (0, 0, 0), larg - 2 * vao)
    y += escrever(d, (vao, y), q["caminho"], fonte(25), (70, 70, 70), larg - 2 * vao) + 12
    fim = 0
    for i, (cor, titulo, frase, pdf, n) in enumerate(q["colunas"]):
        x = vao + i * (cl + vao)
        cor = {"azul": AZUL, "laranja": LARANJA, "verde": VERDE}[cor]
        img = pagina_do_pdf(L.SAIDAS / pdf, n) if pdf else foto
        m = lugar(foto, img) if pdf else np.float64([[1, 0, 0], [0, 1, 0]])
        d.rectangle((x, y, x + cl, y + 58), fill=cor)
        d.text((x + 14, y + 8), titulo, font=fonte(30, True), fill="white")
        escrever(d, (x, y + 68), frase, fonte(25), cor, cl)
        inteira = img if pdf else img[:, int(q["metade"][0] * w):int(q["metade"][1] * w)]
        pg = Image.fromarray(inteira)
        pg.thumbnail((cl, 900), Image.LANCZOS)
        yp = y + 68 + 4 * 34
        tela.paste(pg, (x + (cl - pg.width) // 2, yp))
        d.rectangle((x + (cl - pg.width) // 2 - 1, yp - 1, x + (cl + pg.width) // 2, yp + pg.height), outline=(150, 150, 150))
        yc = yp + 920
        d.text((x, yc), "De perto, o mesmo pedaço:", font=fonte(25, True), fill=cor)
        c = pedaco(img, m, pontos(q["caixa"]), [pontos(k) for k in q["marcas"]], cl)
        tela.paste(c, (x, yc + 40))
        d.rectangle((x - 1, yc + 39, x + cl, yc + 40 + c.height), outline=cor, width=3)
        fim = max(fim, yc + 40 + c.height)
    tela.crop((0, 0, larg, fim + 20)).save(L.PRINTS / f"{q['arquivo']}.jpg", quality=88)
    print(q["arquivo"], tela.width, fim + 20)


if __name__ == "__main__":
    if sys.argv[1] == "quadros":
        L.PRINTS.mkdir(exist_ok=True)
        for q in json.loads((Path(__file__).with_name("quadros.json")).read_text("utf8")):
            if len(sys.argv) < 3 or q["arquivo"] in sys.argv[2:]:
                quadro(q)
    if sys.argv[1] == "rascunho":
        for n in sys.argv[2:]:
            rascunho(n)
