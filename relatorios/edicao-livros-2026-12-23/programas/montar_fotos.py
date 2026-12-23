"""Junta prints da área de trabalho (só a página, o meio da janela) numa imagem só, para olhar várias de uma vez.

Uso: python montar_fotos.py <saida.png> <altura> <foto1.png> [foto2.png ...]
Cada foto: recorta do alto até o fim da faixa do aviso (o meio da janela, sem os painéis) e põe o nome do arquivo em
cima. Só junta imagens; não muda nenhuma.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

saida, alt = sys.argv[1], int(sys.argv[2])
fotos = [Path(a) for a in sys.argv[3:]]
f = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 16)
cs = []
for a in fotos:
    im = Image.open(a).convert("RGB")
    w, h = im.size
    c = im.crop((int(w * 0.03), int(h * 0.04), int(w * 0.60), int(h * 0.86)))
    c.thumbnail((10000, alt))
    cs.append((a.stem, c))
W = sum(c.width + 8 for _, c in cs)
t = Image.new("RGB", (W, alt + 24), (50, 50, 50))
d = ImageDraw.Draw(t)
x = 0
for nome, c in cs:
    t.paste(c, (x, 24)); d.text((x + 4, 2), nome, fill=(255, 230, 120), font=f); x += c.width + 8
t.save(saida)
print(saida)
