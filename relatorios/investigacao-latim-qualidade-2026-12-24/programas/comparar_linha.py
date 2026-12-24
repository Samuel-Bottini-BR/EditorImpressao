"""Monta o print lado a lado: a mesma linha do original e dos PDFs, ampliada igual (no modelo do girar).

Uso: python comparar_linha.py <TRAB> <página (1 = primeira)> <saida_dir>

<TRAB> é a pasta de trabalho (fora do git) com:
  livros/delaudibus.pdf          a cópia do original
  r3/pdfs/delaudibus-E.pdf       o PDF feito do jeito do agente da edição
  r2/pdfs/delaudibus-K.pdf       o PDF feito com o Automático de fábrica
  r3/dados/.../projeto.json      o projeto do jeito do agente (para a faixa "se usasse os pontos da imagem")

O que faz:
1. Tira os pontos de cada lado sem refazer nada: o original desenhado nos pontos da própria imagem (1134 de largura) e a
   imagem guardada dentro de cada PDF (como está no arquivo).
2. Acha no PDF, por comparação de desenho (cv2.matchTemplate), o mesmo pedaço de texto do original.
3. Amplia os dois para o MESMO tamanho na tela (o original 3 vezes, o PDF de 300 pontos 6 vezes), sem suavizar (cada
   ponto vira um quadradinho), e monta as faixas com título.
4. Faixa verde: o próprio programa desenhando a mesma página (pipeline.renderizar_pagina, a função do PDF) a 600 pontos
   por polegada em vez de 300, numa pasta de dados separada. NÃO muda o código: só pede outra resolução à função.
Só lê os PDFs; grava só as imagens em <saida_dir>.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
FONTE = r"C:\Windows\Fonts\segoeui.ttf"
FONTE_N = r"C:\Windows\Fonts\segoeuib.ttf"
AZUL, LARANJA, VERDE, VERMELHO = (38, 110, 220), (230, 120, 20), (40, 150, 70), (210, 30, 30)


def original_nativo(caminho: Path, i: int) -> np.ndarray:
    """A página do original nos pontos da própria imagem (a camada de cima tem 1134 de largura)."""
    doc = fitz.open(caminho)
    pag = doc[i]
    maior = max(pag.get_images(full=True), key=lambda x: x[2] * x[3])
    dpi = maior[2] / (pag.rect.width / 72)
    pix = pag.get_pixmap(matrix=fitz.Matrix(dpi / 72, dpi / 72), colorspace=fitz.csGRAY, alpha=False)
    img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width).copy()
    doc.close()
    return img


def imagem_do_pdf(caminho: Path, i: int) -> np.ndarray:
    """A imagem guardada na página do PDF, ponto por ponto (sem refazer)."""
    doc = fitz.open(caminho)
    xref = doc[i].get_images(full=True)[0][0]
    pix = fitz.Pixmap(doc, xref)
    if pix.n >= 3:
        pix = fitz.Pixmap(fitz.csGRAY, pix)
    img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width).copy()
    doc.close()
    return img


def programa_a(dpi: int, trab: Path, i: int) -> np.ndarray:
    """O próprio programa desenha a página `i` do projeto do jeito do agente, a `dpi` (antes das margens)."""
    os.environ["EDITOR_IMPRESSAO_LOCALAPPDATA_REAL"] = os.environ.get("LOCALAPPDATA", "")
    dados = trab / "dados_simulacao"
    dados.mkdir(parents=True, exist_ok=True)
    os.environ["LOCALAPPDATA"] = str(dados)
    sys.path.insert(0, str(RAIZ))
    from modelos import Projeto
    from core import pipeline

    pj = next((trab / "r3" / "dados").rglob("projeto.json"))
    projeto = Projeto.de_dicionario(json.loads(pj.read_text(encoding="utf-8")))
    doc = fitz.open(projeto.caminho_entrada)
    img, _mono = pipeline.renderizar_pagina(doc, projeto, projeto.paginas[i], dpi=dpi)
    doc.close()
    return img if img.ndim == 2 else cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def achar(grande: np.ndarray, pedaco: np.ndarray) -> tuple[int, int, float]:
    r = cv2.matchTemplate(grande, pedaco, cv2.TM_CCOEFF_NORMED)
    _mn, mx, _l, loc = cv2.minMaxLoc(r)
    return loc[0], loc[1], mx


def ampliar(img: np.ndarray, fator: int) -> Image.Image:
    return Image.fromarray(img).resize((img.shape[1] * fator, img.shape[0] * fator), Image.NEAREST)


def faixa(titulo: str, frase: str, cor, conteudo: Image.Image, largura: int) -> Image.Image:
    f1, f2 = ImageFont.truetype(FONTE_N, 30), ImageFont.truetype(FONTE, 22)
    alto = 90 + conteudo.height + 20
    tela = Image.new("RGB", (largura, alto), (245, 245, 245))
    d = ImageDraw.Draw(tela)
    d.rectangle([0, 0, largura - 1, alto - 1], fill=cor)
    d.text((16, 8), titulo, font=f1, fill="white")
    d.text((16, 50), frase, font=f2, fill="white")
    tela.paste(conteudo.convert("RGB"), (16, 90))
    return tela


def main() -> int:
    trab, pag, saida = Path(sys.argv[1]), int(sys.argv[2]) - 1, Path(sys.argv[3])
    saida.mkdir(parents=True, exist_ok=True)
    orig = original_nativo(trab / "livros" / "delaudibus.pdf", pag)
    e = imagem_do_pdf(trab / "r3" / "pdfs" / "delaudibus-E.pdf", pag)
    k = imagem_do_pdf(trab / "r2" / "pdfs" / "delaudibus-K.pdf", pag)
    p600 = programa_a(600, trab, pag)
    medidas = {"original": orig.shape[::-1], "pdf_editor": e.shape[::-1], "pdf_fabrica": k.shape[::-1],
               "programa_a_600": p600.shape[::-1]}

    # o pedaço: duas linhas de texto no PDF do editor, achadas no original reduzido à metade
    meia = cv2.resize(orig, (orig.shape[1] // 2, orig.shape[0] // 2), interpolation=cv2.INTER_AREA)
    y0 = int(sys.argv[4]) if len(sys.argv) > 4 else 330
    x0 = int(sys.argv[5]) if len(sys.argv) > 5 else 250
    h, w = 64, 300
    pedaco_e = e[y0:y0 + h, x0:x0 + w]
    ox, oy, s1 = achar(meia, pedaco_e)
    corte_o = orig[oy * 2:(oy + h) * 2, ox * 2:(ox + w) * 2]
    kx, ky, s2 = achar(k, cv2.resize(corte_o, (w, h), interpolation=cv2.INTER_AREA))
    corte_k = k[ky:ky + h, kx:kx + w]
    # no desenho a 600 (sem o fundo, como o PDF do editor) o pedaço do PDF do editor, ampliado 2 vezes, acha melhor
    px, py, s3 = achar(p600, cv2.resize(pedaco_e, (w * 2, h * 2), interpolation=cv2.INTER_CUBIC))
    corte_p = p600[py:py + 2 * h, px:px + 2 * w]
    medidas.update({"semelhanca_editor": round(s1, 3), "semelhanca_fabrica": round(s2, 3),
                    "semelhanca_600": round(s3, 3), "pedaco_no_pdf_editor": [x0, y0, w, h],
                    "pedaco_no_original": [ox * 2, oy * 2, w * 2, h * 2]})

    largura = w * 6 + 32
    faixas = [
        faixa("ANTES — o arquivo original", f"{orig.shape[1]} pontos de largura na página; este pedaço tem {w*2} pontos",
              AZUL, ampliar(corte_o, 3), largura),
        faixa("DEPOIS — o PDF do programa, do jeito do agente da edição",
              f"{e.shape[1]} pontos de largura na página (com as margens); o mesmo pedaço tem {w} pontos",
              LARANJA, ampliar(corte_e := pedaco_e, 6), largura),
        faixa("DEPOIS — o PDF do programa, com o Automático de fábrica",
              f"{k.shape[1]} pontos de largura na página; o mesmo pedaço tem {w} pontos", LARANJA,
              ampliar(corte_k, 6), largura),
        faixa("SE o programa usasse os pontos da imagem (simulação)",
              "a mesma função do programa, pedindo 600 pontos por polegada em vez de 300", VERDE,
              ampliar(corte_p, 3), largura),
    ]
    f1, f2 = ImageFont.truetype(FONTE_N, 34), ImageFont.truetype(FONTE, 22)
    topo = 110
    total = Image.new("RGB", (largura, topo + sum(f.height + 12 for f in faixas)), "white")
    d = ImageDraw.Draw(total)
    d.text((16, 10), "A mesma linha, ampliada igual: o PDF guarda metade dos pontos do original", font=f1, fill="black")
    d.text((16, 62), f"De laudibus B. Mariae Virginis, página {pag + 1} — endireitada, cortada, Tirar o fundo, "
                     "Margens iguais (o caminho do agente); a de fábrica: endireitada, cortada, Original.",
           font=f2, fill=(60, 60, 60))
    y = topo
    for f in faixas:
        total.paste(f, (0, y))
        y += f.height + 12
    total.save(saida / f"linha-p{pag + 1:03d}.png")
    for nome, img in (("original", corte_o), ("pdf-editor", corte_e), ("pdf-fabrica", corte_k), ("programa-600", corte_p)):
        Image.fromarray(img).save(saida / f"linha-p{pag + 1:03d}-{nome}-sem-ampliar.png")
    (saida / f"linha-p{pag + 1:03d}.json").write_text(json.dumps(medidas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(medidas, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
