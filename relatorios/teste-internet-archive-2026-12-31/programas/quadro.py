"""Monta as imagens que o Samuel vê, uma por página, no modelo do girar: três colunas com cor e título (azul "COMO VEIO", laranja
"COMO SAI HOJE", verde "COM A FERRAMENTA DO INTERNET ARCHIVE"), a página inteira em cima e o pior pedaço de perto embaixo.

    python quadro.py rascunho <nome> [...]   as três versões na mesma escala, em _tmp (para olhar e escolher o pedaço)
    python quadro.py quadros                 os quadros finais, de quadros.json, em prints/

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


if __name__ == "__main__":
    if sys.argv[1] == "rascunho":
        for n in sys.argv[2:]:
            rascunho(n)
