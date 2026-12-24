"""Monta folhas com a folha de rosto (provável) de cada livro da lista, 8 livros por imagem, para ler a olho (D-1106).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/rostos_de_todos.py <pasta_saida> <ID> [<ID>...]

A página escolhida: a primeira das 30 primeiras cuja camada de texto tem o nome do autor e pouco texto (a folha de
rosto costuma ser assim); sem texto, a página 1. Ao lado, as duas páginas seguintes, porque a folha de rosto às vezes
vem uma depois. O número da página vai em cima, em vermelho. A leitura do volume e do tomo é feita a olho, imagem
por imagem; o que a imagem não mostrar fica anotado como "não conferido".

Só lê os livros. Grava só as imagens na pasta pedida. Seguro mudar: quantos livros por imagem e a altura.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
ALTURA = 430
POR_IMAGEM = 6


def _fonte(t: int):
    try:
        return ImageFont.truetype("arial.ttf", t)
    except OSError:
        return ImageFont.load_default()


def rosto(doc: fitz.Document) -> int:
    melhor = None
    for i in range(min(30, doc.page_count)):
        t = doc[i].get_text("text") or ""
        if re.search(r"lull|lvll|lulli|ferreira|raymund|raimund|ramon", t, re.I) and 15 < len(t) < 900:
            if "google" in t.lower() or "digital copy" in t.lower():
                continue
            return i + 1
        if melhor is None and len(t.strip()) > 15:
            melhor = i + 1
    return 1


def main(argv: list[str]) -> int:
    pasta = Path(argv[0])
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    ids = argv[1:]
    for k in range(0, len(ids), POR_IMAGEM):
        linhas = []
        for ident in ids[k: k + POR_IMAGEM]:
            with fitz.open(regs[ident]["caminho"]) as doc:
                r = rosto(doc)
                imgs = []
                for n in range(r, min(r + 3, doc.page_count + 1)):
                    p = doc[n - 1]
                    z = ALTURA / p.rect.height
                    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csRGB)
                    imgs.append((n, Image.frombytes("RGB", (pix.w, pix.h), pix.samples)))
            linhas.append((ident, regs[ident]["titulo"], imgs))
        larg = 230 + max(sum(im.width + 10 for _, im in l[2]) for l in linhas)
        tela = Image.new("RGB", (larg, len(linhas) * (ALTURA + 34) + 8), "white")
        d = ImageDraw.Draw(tela)
        y = 6
        for ident, titulo, imgs in linhas:
            d.text((6, y + 26), ident, fill="black", font=_fonte(22))
            d.text((6, y + 56), titulo[:24], fill="black", font=_fonte(15))
            d.text((6, y + 76), titulo[24:48], fill="black", font=_fonte(15))
            x = 230
            for n, im in imgs:
                d.text((x, y), f"página {n}", fill="red", font=_fonte(17))
                tela.paste(im, (x, y + 22))
                x += im.width + 10
            y += ALTURA + 34
        saida = pasta / f"rostos_{k // POR_IMAGEM + 1:02d}.png"
        pasta.mkdir(parents=True, exist_ok=True)
        tela.save(saida)
        print(saida, [l[0] for l in linhas], [[n for n, _ in l[2]] for l in linhas])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
