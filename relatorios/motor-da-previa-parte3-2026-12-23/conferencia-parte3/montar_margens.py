"""O print do achado 1 (a figurinha errada depois de dois Ctrl+Z, com Margens iguais). Uso: montar_margens.py <pasta conferencia-parte3>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path(sys.argv[1])
F = lambda t, n=False: ImageFont.truetype("arialbd.ttf" if n else "arial.ttf", t)
tela = Image.new("RGB", (1060, 640), "white"); d = ImageDraw.Draw(tela)
d.text((16, 12), 'A figurinha fica errada depois de dois Ctrl+Z seguidos', font=F(25, True), fill="black")
d.text((16, 46), '"Na escola de Jesus" em folhas duplas, página 3. Caminho: Automático com tudo ligado (também Margens iguais), Mágico pro.', font=F(17), fill="black")
d.text((16, 68), 'Depois: girar só a página 3, mudar a 2 de lugar, dois Ctrl+Z.', font=F(17), fill="black")
for x, titulo, frase, cor, arq in ((0, "NO PDF (certo)", "as margens como elas saem no livro", (31, 95, 191), "4-p3-pdf.png"),
                                   (530, "NA TIRA E EM TODAS AS PÁGINAS", "a página com as margens mais estreitas que no PDF", (34, 139, 70), "4-p3-figurinha.png")):
    d.rectangle((x, 96, x + 529, 154), fill=cor)
    d.text((x + 16, 100), titulo, font=F(22, True), fill="white"); d.text((x + 16, 129), frase, font=F(17), fill="white")
    im = Image.open(R / "corrida" / arq).convert("RGB"); im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    tela.paste(im, (x + 90, 170)); d.rectangle((x + 89, 169, x + 90 + im.width, 170 + im.height), outline=(200, 0, 0) if x else (120, 120, 120), width=4 if x else 1)
tela.save(R / "margens-desfazer.png")
