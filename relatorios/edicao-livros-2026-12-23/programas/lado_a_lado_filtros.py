"""Monta a comparação dos filtros de uma página: a página inteira em cada filtro e um pedaço ampliado, lado a lado.

Uso: python lado_a_lado_filtros.py <prefixo> <x0> <y0> <largura> <altura> <saida.png> [legenda]
  <prefixo>: ex. saida_edicao3b/comparar/LUL067-p040 (lê <prefixo>-<filtro>.png, as imagens que a tela cheia dos filtros
  do programa mostrou); o pedaço é dado em frações da página (0 a 1).
Só junta imagens que o programa fez; não muda nenhuma delas além de ampliar o pedaço (sem suavizar: vizinho mais
próximo, para não esconder serrilhado).
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

NOMES = [("original", "Original"), ("preto_e_branco", "Preto e branco"), ("melhorar", "Melhorar"),
         ("magico_pro", "Mágico pro"), ("tirar_fundo", "Tirar o fundo")]


def main() -> int:
    prefixo = sys.argv[1]
    x0, y0, lg, al = (float(v) for v in sys.argv[2:6])
    saida = Path(sys.argv[6])
    legenda = sys.argv[7] if len(sys.argv) > 7 else ""
    fonte = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 26)
    fonte_p = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 20)
    colunas = []
    for chave, nome in NOMES:
        arq = Path(f"{prefixo}-{chave}.png")
        if not arq.exists():
            continue
        im = Image.open(arq).convert("RGB")
        w, h = im.size
        inteira = im.resize((420, int(420 * h / w)), Image.LANCZOS)
        caixa = (int(x0 * w), int(y0 * h), int((x0 + lg) * w), int((y0 + al) * h))
        pedaco = im.crop(caixa)
        escala = 420 / pedaco.width
        pedaco = pedaco.resize((420, int(pedaco.height * escala)), Image.NEAREST)
        d = ImageDraw.Draw(inteira)
        fx = 420 / w
        d.rectangle([caixa[0] * fx, caixa[1] * fx, caixa[2] * fx, caixa[3] * fx], outline=(220, 30, 30), width=3)
        colunas.append((nome, inteira, pedaco))
    alt = 50 + max(c[1].height for c in colunas) + 12 + max(c[2].height for c in colunas) + (40 if legenda else 0)
    folha = Image.new("RGB", (len(colunas) * 440 + 20, alt), (60, 60, 60))
    d = ImageDraw.Draw(folha)
    for k, (nome, inteira, pedaco) in enumerate(colunas):
        x = 20 + k * 440
        d.text((x, 10), nome, fill=(255, 255, 255), font=fonte)
        folha.paste(inteira, (x, 50))
        folha.paste(pedaco, (x, 50 + inteira.height + 12))
    if legenda:
        d.text((20, alt - 34), legenda, fill=(255, 230, 120), font=fonte_p)
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida)
    print(saida)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
