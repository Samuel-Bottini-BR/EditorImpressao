"""Tira de cada folha do impresso a imagem no tamanho em que ela esta no PDF, ja de pe.
Uso: tirar_imagens.py <impresso.pdf> <pasta de rascunho>. So le o PDF; grava so na pasta de rascunho.
(Copiado da conferencia das Filosofias.)"""
import fitz, sys, os
pdf, dest = sys.argv[1:]
os.makedirs(dest, exist_ok=True)
d = fitz.open(pdf)
for i, g in enumerate(d):
    larg = g.get_images()[0]
    z = max(larg[2], larg[3]) / max(g.rect.width, g.rect.height)   # mesmo numero de pontos da imagem
    g.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csGRAY).save(os.path.join(dest, f"f{i+1:03d}.png"))
print(len(d))
