"""O print do achado 2 (a falha que passa fica guardada), no modelo do girar. Uso: montar_falha.py <pasta conferencia-parte3>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
F = lambda t, n=False: ImageFont.truetype("arialbd.ttf" if n else "arial.ttf", t)
tela = Image.new("RGB", (1060, 800), "white"); d = ImageDraw.Draw(tela)
d.text((16, 12), 'Uma falha que passa fica guardada: "Na escola de Jesus", página 12', font=F(25, True), fill="black")
d.text((16, 46), 'Caminho: nada ligado no Automático, Preto e branco. A falha foi posta por mim, uma vez só; depois o livro foi reaberto.', font=F(17), fill="black")
for x, titulo, frase, cor, arq in ((0, "PROGRAMA DE ANTES, ao reabrir", "a página volta certa, igual ao PDF", (31, 95, 191), "falha-pdf.png"),
                                   (530, "PROGRAMA DE AGORA, ao reabrir", "a página volta com a gravura estourada; o PDF sai certo", (34, 139, 70), "falha-tela.png")):
    d.rectangle((x, 78, x + 529, 136), fill=cor)
    d.text((x + 16, 82), titulo, font=F(22, True), fill="white"); d.text((x + 16, 111), frase, font=F(17), fill="white")
    im = Image.open(R / "disco" / arq).convert("RGB"); im = im.resize((round(im.width * 0.8), round(im.height * 0.8)), Image.LANCZOS)
    tela.paste(im, (x + 40, 150)); d.rectangle((x + 39, 149, x + 40 + im.width, 150 + im.height), outline=(120, 120, 120))
    if arq == "falha-tela.png":
        d.rectangle((x + 40 + 34, 150 + 20, x + 40 + 392, 150 + 268), outline=(200, 0, 0), width=4)
tela.crop((0, 0, 1060, 500)).save(R / "falha-guardada.png")          # a parte de cima da página, onde está a gravura
