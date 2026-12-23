"""Monta uma imagem de prova no modelo do girar (CLAUDE.md §10): um título, uma linha do caso, e faixas coloridas lado a
lado (azul = original / antes; laranja = o que saiu errado; verde = como ficou), cada uma com o seu título grande, uma
frase do que acontece e o que olhar circulado em vermelho, sem cobrir o conteúdo.

Uso: python prova.py <especificacao.json>

A especificação:
{
  "saida": "caminho.png", "titulo": "...", "linha": "livro, página, caminho, cliques",
  "altura": 900,                       (altura de cada painel, em pontos da imagem final)
  "paineis": [
    {"fonte": "pdf" | "png", "arquivo": "...", "pagina": 33 (só pdf, 1 = a primeira), "dpi": 150,
     "recorte": [x0, y0, x1, y1] (frações da página, opcional),
     "cor": "azul" | "laranja" | "verde", "rotulo": "ANTES ...", "frase": "...",
     "circulo": [x0, y0, x1, y1] (frações DO RECORTE, opcional)}
  ]
}
Só lê os PDFs e imagens; o desenho por cima (título, faixa, círculo) fica fora da página ou é só o contorno.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import fitz
from PIL import Image, ImageDraw, ImageFont

CORES = {"azul": (40, 110, 220), "laranja": (230, 120, 20), "verde": (30, 150, 70), "cinza": (110, 110, 110)}


def _imagem(p: dict) -> Image.Image:
    if p["fonte"] == "pdf":
        with fitz.open(p["arquivo"]) as doc:
            pg = doc[p["pagina"] - 1]
            r = pg.rect
            clip = None
            if p.get("recorte"):
                x0, y0, x1, y1 = p["recorte"]
                clip = fitz.Rect(r.x0 + x0 * r.width, r.y0 + y0 * r.height, r.x0 + x1 * r.width,
                                 r.y0 + y1 * r.height)
            pix = pg.get_pixmap(dpi=p.get("dpi", 150), clip=clip, colorspace=fitz.csRGB, alpha=False)
            return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    im = Image.open(p["arquivo"]).convert("RGB")
    if p.get("recorte"):
        x0, y0, x1, y1 = p["recorte"]
        w, h = im.size
        im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    return im


def _quebrar(d: ImageDraw.ImageDraw, texto: str, fonte, largura: int) -> list[str]:
    linhas, atual = [], ""
    for palavra in texto.split():
        tentativa = (atual + " " + palavra).strip()
        if d.textlength(tentativa, font=fonte) <= largura:
            atual = tentativa
        else:
            if atual:
                linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas


def main() -> int:
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    altura = spec.get("altura", 900)
    f_tit = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 34)
    f_lin = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 22)
    f_rot = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 28)
    f_fra = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 21)
    paineis = []
    for p in spec["paineis"]:
        im = _imagem(p)
        esc = altura / im.height
        im = im.resize((max(1, int(im.width * esc)), altura), Image.LANCZOS)
        if p.get("circulo"):
            d = ImageDraw.Draw(im)
            x0, y0, x1, y1 = p["circulo"]
            w, h = im.size
            folga = 8
            d.ellipse([x0 * w - folga, y0 * h - folga, x1 * w + folga, y1 * h + folga], outline=(220, 20, 20), width=5)
        paineis.append((p, im))
    larg_painel = [max(im.width, 360) for _, im in paineis]
    larg = sum(larg_painel) + 30 * (len(paineis) + 1)
    rascunho = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    linhas_cab = _quebrar(rascunho, spec.get("linha", ""), f_lin, larg - 60)
    cab = 30 + 46 + 30 * len(linhas_cab) + 20
    alturas_frase = []
    for (p, im), lp in zip(paineis, larg_painel):
        alturas_frase.append(len(_quebrar(rascunho, p.get("frase", ""), f_fra, lp - 10)))
    pe = 50 + 28 * max(alturas_frase or [1]) + 20
    folha = Image.new("RGB", (larg, cab + pe + altura + 30), (250, 250, 250))
    d = ImageDraw.Draw(folha)
    d.text((30, 24), spec.get("titulo", ""), fill=(20, 20, 20), font=f_tit)
    for k, linha in enumerate(linhas_cab):
        d.text((30, 76 + 30 * k), linha, fill=(60, 60, 60), font=f_lin)
    x = 30
    for (p, im), lp in zip(paineis, larg_painel):
        cor = CORES.get(p.get("cor", "cinza"), CORES["cinza"])
        d.rectangle([x - 6, cab - 6, x + lp + 6, cab + pe + altura + 6], fill=cor)
        d.text((x + 6, cab + 4), p.get("rotulo", ""), fill=(255, 255, 255), font=f_rot)
        for k, linha in enumerate(_quebrar(d, p.get("frase", ""), f_fra, lp - 10)):
            d.text((x + 6, cab + 44 + 28 * k), linha, fill=(255, 255, 255), font=f_fra)
        folha.paste(im, (x + (lp - im.width) // 2, cab + pe))
        x += lp + 30
    saida = Path(spec["saida"])
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida)
    print(saida)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
