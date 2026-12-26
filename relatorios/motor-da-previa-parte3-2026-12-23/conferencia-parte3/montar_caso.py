"""O print do caso do Samuel: antes x agora, no modelo do girar. Uso: montar_caso.py <pasta conferencia-parte3>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
F = lambda t, n=False: ImageFont.truetype("arialbd.ttf" if n else "arial.ttf", t)
LARG, MIN = 1060, 330
tela = Image.new("RGB", (LARG, 1000), "white")
d = ImageDraw.Draw(tela)
d.text((16, 12), 'O seu caso: "Na escola de Jesus", páginas 12 e 13', font=F(26, True), fill="black")
d.text((16, 46), 'Caminho: livro aberto do zero, nada ligado no Automático, Mágico pro nas duas páginas, "escolher páginas..."', font=F(18), fill="black")
y = 78
for titulo, frase, cor, pasta, errado in (
        ("ANTES", 'a figurinha mostrava a página sem o filtro', (31, 95, 191), "caso-antes", True),
        ("AGORA", 'a figurinha é igual à página do PDF', (34, 139, 70), "caso-agora", False)):
    d.rectangle((0, y, LARG, y + 58), fill=cor)
    d.text((16, y + 4), titulo, font=F(24, True), fill="white")
    d.text((16, y + 33), frase, font=F(17), fill="white")
    y += 64
    x = 16
    for p in (12, 13):
        for nome, arq in ((f"p. {p}, figurinha", f"p{p}-escolher.png"), (f"p. {p}, no PDF", f"p{p}-pdf.png")):
            im = Image.open(R / pasta / arq).convert("RGB")
            im = im.resize((round(im.width * MIN / im.height), MIN), Image.LANCZOS)
            marca = errado and "figurinha" in nome
            d.text((x, y), nome, font=F(18, True), fill=(200, 0, 0) if marca else "black")
            tela.paste(im, (x, y + 26))
            d.rectangle((x - 1, y + 25, x + im.width, y + 26 + im.height), outline=(200, 0, 0) if marca else (120, 120, 120), width=4 if marca else 1)
            x += 258
    y += MIN + 44
tela.crop((0, 0, LARG, y)).save(R / "caso-do-samuel.png")
