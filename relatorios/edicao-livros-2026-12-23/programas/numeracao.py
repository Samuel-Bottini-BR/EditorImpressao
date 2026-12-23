"""Confere a numeração impressa de um livro inteiro, página por página, lendo o número no alto e no pé de cada página
com o Tesseract (o leitor de texto instalado no PC, `C:\\Program Files\\Tesseract-OCR`), também nos livros só de imagem.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/numeracao.py <pdf> [--metades]

`<pdf>`: de preferência o PDF editado (as páginas já divididas e na ordem do livro). `--metades`: o PDF original de duas
páginas por folha (cada folha é lida como esquerda e direita).

O que faz: em cada página, recorta a faixa do alto e a do pé (10% da altura cada), lê com o Tesseract e pega o número
de 1 a 3 algarismos que está no começo ou no fim de uma linha dessas faixas (o número da página fica ali). Depois calcula
a diferença "número impresso - página do PDF" e aponta onde ela muda e as duas vizinhas confirmam (página que falta:
a diferença sobe; página repetida ou fora de ordem: desce ou volta). Escreve também quantas páginas tiveram número
lido, para ninguém confundir "sem salto" com "não leu".

É TRIAGEM: o leitor erra número (lê 136 por 186). Cada salto apontado se confere a olho, abrindo as páginas, antes de
virar aviso. Só lê o PDF; grava as faixas lidas numa pasta temporária do sistema.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

import fitz
import numpy as np
from PIL import Image

TESSERACT = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def faixas(pix_img: Image.Image) -> Image.Image:
    """A faixa do alto e a do pé, uma embaixo da outra, com um espaço branco no meio."""
    w, h = pix_img.size
    alto = pix_img.crop((0, 0, w, int(h * 0.10)))
    pe = pix_img.crop((0, int(h * 0.90), w, h))
    tela = Image.new("L", (w, alto.height + pe.height + 40), 255)
    tela.paste(alto, (0, 0))
    tela.paste(pe, (0, alto.height + 40))
    return tela


def ler_numero(img: Image.Image, tmp: Path) -> int | None:
    arq = tmp / "f.png"
    img.save(arq)
    r = subprocess.run([TESSERACT, str(arq), "stdout", "--psm", "6", "-l", "eng"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    for linha in r.stdout.splitlines():
        linha = linha.strip()
        if not linha:
            continue
        m = re.match(r"^(\d{1,3})\b", linha) or re.search(r"\b(\d{1,3})$", linha)
        if m:
            return int(m.group(1))
    return None


def paginas(doc, metades: bool):
    for i in range(doc.page_count):
        pix = doc[i].get_pixmap(dpi=200, colorspace=fitz.csGRAY, alpha=False)
        img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        if metades:
            w = img.width
            yield f"{i + 1}e", img.crop((0, 0, w // 2, img.height))
            yield f"{i + 1}d", img.crop((w // 2, 0, w, img.height))
        else:
            yield str(i + 1), img


def main(argv: list[str]) -> int:
    pdf = argv[0]
    metades = "--metades" in argv
    doc = fitz.open(pdf)
    lidos = []
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        for k, (nome, img) in enumerate(paginas(doc, metades), 1):
            lidos.append((k, nome, ler_numero(faixas(img), tmp)))
    com = [(k, n, v) for k, n, v in lidos if v is not None]
    print(f"{pdf}: {len(lidos)} páginas; número lido em {len(com)}")
    # a diferença impresso - posição, e onde ela muda de forma confirmada pelas vizinhas
    dif = [(k, n, v, v - k) for k, n, v in com]
    saltos = []
    for j in range(1, len(dif) - 1):
        a, b, c = dif[j - 1][3], dif[j][3], dif[j + 1][3]
        if a != b and b == c:
            # confirma: duas leituras seguidas com a diferença nova, e a anterior com a velha
            antes = [d[3] for d in dif[max(0, j - 3):j]]
            if antes.count(a) >= 2 or j < 3:
                saltos.append((dif[j - 1][1], dif[j - 1][2], dif[j][1], dif[j][2], b - a))
    print("diferenças mais comuns (número impresso - página do PDF):",
          sorted({d[3] for d in dif}, key=lambda x: -sum(1 for e in dif if e[3] == x))[:5])
    print("saltos confirmados (página, número lido -> página, número lido, quanto mudou):")
    for s in saltos:
        print("  ", s)
    print("leituras (página: número):", " ".join(f"{n}:{v}" for _, n, v in com))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
