"""A linha em que o programa dividiu cada folha, medida contra o texto dos dois lados (continuação 5, 31/12/2026; o revisor da
"Filosofia e cosmovisão" achou 72 folhas divididas fora da dobra, sem aviso).

Uso: python linha_da_divisao.py <nome do projeto> <livro.pdf em livros/> [folga mínima em mm, de fábrica 4]
Lê a posição da linha no projeto guardado (`posicao_corte`) e, na folha original, procura os blocos de texto: colunas com
tinta espalhada pela altura (a sombra e o fio da lombada, que são tinta contínua em pé, saem da conta). Diz, em mm, quanto
branco há da linha até o texto da esquerda e o da direita, e quanto ela está fora do meio do vão. Monta um mosaico das folhas
em que ela chega perto do texto (menos que a folga) ou foge do meio mais de 8 mm, com a linha em vermelho.
Só lê. Triagem: quem decide é o olho, no mosaico. Seguro mudar: a folga. Arriscado: confiar nela em folha de pouco texto.
"""
from __future__ import annotations

import json
import sys

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from lugares import CONF, DADOS, LIVROS

DPI = 75


def limites_do_texto(cinza: np.ndarray, linha: float) -> tuple[float | None, float | None]:
    """Fim do texto da esquerda e começo do da direita, em pontos da miniatura. Linha de texto = borrão largo e baixo depois
    de juntar as letras na horizontal; a sombra da lombada (alta e estreita) não passa."""
    tinta = (cinza < 140).astype(np.uint8)
    junto = cv2.morphologyEx(tinta, cv2.MORPH_CLOSE, np.ones((1, 9), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(junto)
    esq, dir_ = [], []
    for x, y, w, h, a in st[1:]:
        if w < 25 or h > 14 or w < 2 * h:
            continue
        (esq if x + w / 2 < linha else dir_).append((x, x + w))
    e = float(np.percentile([b for _, b in esq], 95)) if len(esq) >= 3 else None
    d = float(np.percentile([a for a, _ in dir_], 5)) if len(dir_) >= 3 else None
    return e, d


def main() -> int:
    nome, livro = sys.argv[1], sys.argv[2]
    folga = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0
    pj = json.loads((DADOS / "EditorImpressao/projetos" / nome / "projeto.json").read_text(encoding="utf-8"))
    doc = fitz.open(LIVROS / livro)
    mm = 25.4 / DPI
    ruins = []
    for f in pj["folhas"]:
        if not f["dividir"]:
            continue
        i = f["indice"]
        pix = doc[i].get_pixmap(dpi=DPI, colorspace=fitz.csGRAY, alpha=False)
        g = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width)
        x = f["posicao_corte"] * pix.width
        e, d = limites_do_texto(g, x)
        ge = None if e is None else (x - e) * mm
        gd = None if d is None else (d - x) * mm
        fora = None if ge is None or gd is None else (ge - gd) / 2
        perto = min(v for v in (ge, gd, 99) if v is not None)
        longe_do_meio = abs(f["posicao_corte"] - 0.5) > 0.06
        if perto < folga or (fora is not None and abs(fora) > 8) or longe_do_meio:
            ruins.append((i + 1, g, x, ge, gd, fora))
    r1 = lambda v: "-" if v is None else f"{v:.1f}"
    print(f"{nome}: {len(ruins)} folhas para olhar")
    for n, _, x, ge, gd, fora in ruins:
        print(f"  folha {n}: esquerda {r1(ge)} mm, direita {r1(gd)} mm, fora do meio {r1(fora)} mm")
    if ruins:
        fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 16)
        L, H, C = 420, 330, 6
        mos = Image.new("RGB", (L * C, H * ((len(ruins) + C - 1) // C)), "#777")
        for k, (n, g, x, ge, gd, fora) in enumerate(ruins):
            im = Image.fromarray(g).convert("RGB")
            ImageDraw.Draw(im).line([(x, 0), (x, im.height)], fill="red", width=3)
            z = min((L - 8) / im.width, (H - 26) / im.height)
            im = im.resize((round(im.width * z), round(im.height * z)), Image.LANCZOS)
            px, py = (k % C) * L + 4, (k // C) * H + 22
            mos.paste(im, (px, py))
            ImageDraw.Draw(mos).text((px, py - 20), f"folha {n}: {r1(ge)} | {r1(gd)}", fill="yellow", font=fonte)
        CONF.mkdir(parents=True, exist_ok=True)
        mos.save(CONF / f"{nome}-divisao.png")
        print(CONF / f"{nome}-divisao.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
