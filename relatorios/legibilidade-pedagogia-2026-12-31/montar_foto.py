"""Monta a foto da pergunta das 30 páginas borradas do Dicionário de pedagogia, vol. I (31/12/2026, D-1199): a página 204 do
livro inteira e o pedaço borrado de perto, na foto original, no Preto e branco com a Força do preto 100 e no jeito novo (a página
marcada inteira como gravura, "Gravuras em tons de cinza" e "Igualar a luz da página"). Uso: python montar_foto.py <pasta dos
desenhos> <saída>. Os desenhos vêm de `desenhar.py`, desta pasta."""
import sys
from PIL import Image, ImageDraw, ImageFont
S, saida = sys.argv[1], sys.argv[2]
N = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 40); T = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 28)
F = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 34)
faixas = [("original", "#266cde", "ANTES — a foto do livro", "a letra inteira, em papel cinza"),
          ("auto-100", "#e47614", "Como estava guardado", "Preto e branco, força no máximo: entope a letra"),
          ("cinza-area-luz", "#1f9747", "O jeito que achei agora", "a letra da foto, com o papel quase branco")]
L = 900; im = Image.new("RGB", (3 * (L + 20) + 20, 2060), "#fafafa"); d = ImageDraw.Draw(im)
d.text((20, 14), "Dicionário de pedagogia, volume I — a página 204 de três jeitos", font=N, fill="#111")
d.text((20, 68), "Em cima, o pedaço borrado, ampliado. Embaixo, a página inteira. O círculo vermelho mostra de onde veio o pedaço.", font=T, fill="#444")
for k, (n, cor, tit, sub) in enumerate(faixas):
    x = 20 + k * (L + 20); p = Image.open(f"{S}/208-{n}.png").convert("RGB")
    d.rectangle((x, 120, x + L, 2040), outline=cor, width=6); d.rectangle((x, 120, x + L, 225), fill=cor)
    d.text((x + 16, 126), tit, font=F, fill="white"); d.text((x + 16, 176), sub, font=T, fill="white")
    c = p.crop((615, 1495, 1185, 1740)); c = c.resize((L - 12, int(c.height * (L - 12) / c.width)), Image.LANCZOS); im.paste(c, (x + 6, 225))
    y = 225 + c.height + 16; h = 2034 - y; g = p.resize((int(p.width * h / p.height), h), Image.LANCZOS); gx = x + (L - g.width) // 2; im.paste(g, (gx, y))
    e = h / p.height; d.ellipse((gx + 590 * e, y + 1470 * e, gx + 1215 * e, y + 1765 * e), outline="#e00000", width=5)
im.save(saida); print(im.size)
