"""Monta a foto de uma página NÃO borrada do Dicionário de pedagogia, vol. I, para o Samuel escolher se o livro inteiro sai em
cinza (31/12/2026): em cima um pedaço no tamanho 3x, embaixo a página inteira. Uso: python montar_foto_boa.py <pasta dos desenhos>
<página do PDF> <saída> <x> <y>. Os desenhos vêm de `desenhar_pagina_boa.py`."""
import sys
from PIL import Image, ImageDraw, ImageFont
S, n, saida, X, Y = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
N = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 40); T = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 28)
F = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 34)
faixas = [("original", "#266cde", "ANTES — a foto do livro", "papel cinza"),
          ("auto-100", "#e47614", "Preto e branco (como está guardado)", "papel branco, letra em preto puro"),
          ("cinza-area-luz", "#1f9747", "Como gravura em cinza", "letra da foto, papel quase branco")]
L = 900; im = Image.new("RGB", (3 * (L + 20) + 20, 2060), "#fafafa"); d = ImageDraw.Draw(im)
d.text((20, 14), f"Dicionário de pedagogia, volume I — uma página que NÃO está borrada (página {n} do PDF)", font=N, fill="#111")
d.text((20, 68), "Em cima, um pedaço ampliado. Embaixo, a página inteira. O círculo vermelho mostra de onde veio o pedaço.", font=T, fill="#444")
for k, (a, cor, tit, sub) in enumerate(faixas):
    x = 20 + k * (L + 20); p = Image.open(f"{S}/{n}-{a}.png").convert("RGB")
    d.rectangle((x, 120, x + L, 2040), outline=cor, width=6); d.rectangle((x, 120, x + L, 225), fill=cor)
    d.text((x + 16, 126), tit, font=F, fill="white"); d.text((x + 16, 176), sub, font=T, fill="white")
    c = p.crop((X, Y, X + 450, Y + 220)); c = c.resize((L - 12, int(c.height * (L - 12) / c.width)), Image.LANCZOS); im.paste(c, (x + 6, 225))
    y = 225 + c.height + 16; h = 2034 - y; g = p.resize((int(p.width * h / p.height), h), Image.LANCZOS); gx = x + (L - g.width) // 2; im.paste(g, (gx, y))
    e = h / p.height; d.ellipse((gx + (X - 30) * e, y + (Y - 30) * e, gx + (X + 480) * e, y + (Y + 250) * e), outline="#e00000", width=5)
im.save(saida); print(im.size)
