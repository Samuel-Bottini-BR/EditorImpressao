"""As imagens da conferência "os arquivos estão inteiros?" (D-1116): as páginas que sobram ou faltam, e as amostras.

Uso (da pasta da cópia de trabalho):
    python .../imagem_das_sobras.py paginas <saida.png> "<rótulo>" ID:p1,p2,... ["<rótulo>" ID:p1,...]
        uma linha por pedido, com as páginas grandes (altura 760 pontos), o número da página em cima, para abrir e
        dizer o que cada uma é (capa, folha em branco, folha da biblioteca, régua de cor, página do livro);
    python .../imagem_das_sobras.py amostra <saida.png> GRUPO|ID_A|ID_B [N, padrão 20] [início] [quantas]
        para os arquivos só de imagem: um par de páginas a cada N do alinhamento (`saida_edicao3b/inteiros.json`), lado a
        lado, a metade de cima de cada uma em tamanho de ler (o título corrente, o número e as primeiras linhas), para
        confirmar a olho que o texto é o mesmo nos dois arquivos.

Só lê os livros. Grava só a imagem pedida. Seguro mudar: tamanhos. Arriscado: nada.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
INTEIROS = RAIZ / "saida_edicao3b" / "inteiros.json"


def _fonte(t: int):
    try:
        return ImageFont.truetype("arialbd.ttf", t)
    except OSError:
        return ImageFont.load_default()


def _desenho(doc: fitz.Document, n: int, altura: int, metade: bool = False) -> Image.Image:
    p = doc[n - 1]
    r = p.rect
    clip = fitz.Rect(r.x0, r.y0, r.x1, r.y0 + r.height * 0.45) if metade else r
    z = altura / clip.height
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), clip=clip, colorspace=fitz.csRGB)
    return Image.frombytes("RGB", (pix.w, pix.h), pix.samples)


def _montar(linhas: list[tuple[str, list[tuple[str, Image.Image]]]], saida: Path) -> None:
    larg = max(sum(im.width + 14 for _, im in l[1]) for l in linhas) + 30
    alt = sum(max(im.height for _, im in l[1]) + 80 for l in linhas) + 10
    tela = Image.new("RGB", (larg, alt), "white")
    d = ImageDraw.Draw(tela)
    y = 8
    for rotulo, imgs in linhas:
        d.text((14, y), rotulo, fill="black", font=_fonte(26))
        x = 14
        for leg, im in imgs:
            d.text((x, y + 36), leg, fill="red", font=_fonte(22))
            tela.paste(im, (x, y + 66))
            d.rectangle([x - 1, y + 65, x + im.width, y + 66 + im.height], outline=(150, 150, 150))
            x += im.width + 14
        y += max(im.height for _, im in imgs) + 80
    saida.parent.mkdir(parents=True, exist_ok=True)
    tela.save(saida)
    print(saida, tela.size)


def main(argv: list[str]) -> int:
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    altura = 760
    if argv and argv[0].startswith("--altura="):  # páginas menores quando são muitas (o padrão é 760 pontos)
        altura = int(argv[0].split("=")[1])
        argv = argv[1:]
    modo, saida = argv[0], Path(argv[1])
    linhas = []
    if modo == "paginas":
        resto = argv[2:]
        for rotulo, pedido in zip(resto[0::2], resto[1::2]):
            ident, ps = pedido.split(":")
            with fitz.open(regs[ident]["caminho"]) as doc:
                imgs = [(f"{ident} p. {n}", _desenho(doc, n, altura)) for n in map(int, ps.split(",")) if 0 < n <= doc.page_count]
            linhas.append((rotulo, imgs))
    else:
        chave = argv[2]
        passo = int(argv[3]) if len(argv) > 3 else 20
        inicio = int(argv[4]) if len(argv) > 4 else 0      # qual amostra começa esta imagem
        quantas = int(argv[5]) if len(argv) > 5 else 999   # quantas amostras nesta imagem
        _, ia, ib = chave.split("|")
        r = json.loads(INTEIROS.read_text(encoding="utf-8"))[chave]
        amostra = r["pares"][::passo][inicio: inicio + quantas]
        with fitz.open(regs[ia]["caminho"]) as da, fitz.open(regs[ib]["caminho"]) as db:
            for i, j, _ in amostra:
                linhas.append((f"{ia} p. {i}  ×  {ib} p. {j}",
                               [(ia, _desenho(da, i, 360, metade=True)), (ib, _desenho(db, j, 360, metade=True))]))
    _montar(linhas, saida)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
