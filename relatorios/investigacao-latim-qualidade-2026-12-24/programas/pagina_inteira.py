"""A página inteira lado a lado: o original e o PDF do jeito do agente, cada um com o tamanho que o arquivo diz.

Uso: python pagina_inteira.py <TRAB> <página> <saida.png>
Os dois desenhados na mesma escala (1 cm = 60 pontos na imagem), para ver a proporção das "Margens iguais" (10 mm dos
lados, 5 mm em cima e embaixo) perto de um texto de 4,8 cm. Só lê os PDFs.
"""
import sys
from pathlib import Path
import fitz
from PIL import Image, ImageDraw, ImageFont

trab, pag, saida = Path(sys.argv[1]), int(sys.argv[2]) - 1, Path(sys.argv[3])
CM = 60
F1, F2 = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 26), ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 20)


def desenhar(caminho):
    doc = fitz.open(caminho)
    p = doc[pag]
    zoom = CM * 2.54 / 72
    pix = p.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    cm = (round(p.rect.width / 72 * 2.54, 1), round(p.rect.height / 72 * 2.54, 1))
    doc.close()
    return img, cm


a, cma = desenhar(trab / "livros" / "delaudibus.pdf")
b, cmb = desenhar(trab / "r3" / "pdfs" / "delaudibus-E.pdf")
larg = 40 + a.width + 80 + b.width + 40
alto = 150 + max(a.height, b.height) + 40
t = Image.new("RGB", (max(larg, 1000), alto), (235, 235, 235))
d = ImageDraw.Draw(t)
d.text((20, 10), "A página inteira, na mesma escala", font=F1, fill="black")
d.text((20, 48), f"De laudibus, página {pag + 1}. Esquerda: o arquivo original ({cma[0]} x {cma[1]} cm, o que ele diz).",
       font=F2, fill=(40, 40, 40))
d.text((20, 74), f"Direita: o PDF do programa, do jeito do agente ({cmb[0]} x {cmb[1]} cm): texto de 4,8 cm, "
       "margens de 1 cm.", font=F2, fill=(40, 40, 40))
d.text((20, 100), "Um livro de verdade deste tamanho (fólio) tem uns 20 x 29 cm.", font=F2, fill=(200, 30, 30))
t.paste(a, (40, 150))
d.rectangle([40 - 3, 147, 40 + a.width + 2, 150 + a.height + 2], outline=(38, 110, 220), width=3)
x = 40 + a.width + 80
t.paste(b, (x, 150))
d.rectangle([x - 3, 147, x + b.width + 2, 150 + b.height + 2], outline=(230, 120, 20), width=3)
t.save(saida)
print(cma, cmb, a.size, b.size)
