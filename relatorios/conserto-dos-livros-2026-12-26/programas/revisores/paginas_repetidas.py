"""Procura páginas repetidas no PDF editado: compara cada página com as 4 anteriores, pela imagem reduzida (tinta em
blocos de 2 mm), e dá a parte da tinta que coincide. Página repetida (o mesmo pedaço do livro escaneado duas vezes)
dá perto de 1; páginas diferentes, perto de 0. Só lê o PDF.

Copiado do mesmo ramo (26/12), só com o limite de 0,60 para 0,65 (D-1184).
Uso: python paginas_repetidas.py <editado.pdf>
"""
import sys

import fitz
import numpy as np


def assinatura(pagina):
    pix = pagina.get_pixmap(dpi=50, colorspace=fitz.csGRAY, alpha=False)
    a = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width) < 128
    b = 4  # 4 pontos a 50 ppp = ~2 mm
    h, w = (a.shape[0] // b) * b, (a.shape[1] // b) * b
    return a[:h, :w].reshape(h // b, b, w // b, b).mean((1, 3)) > 0.08


def main(pdf):
    d = fitz.open(pdf)
    ass = [assinatura(p) for p in d]
    for i in range(d.page_count):
        if ass[i].sum() < 50:
            continue
        for j in range(max(0, i - 4), i):
            if ass[j].shape != ass[i].shape or ass[j].sum() < 50:
                continue
            # tolera deslocamento de até 3 blocos
            melhor = 0.0
            for dy in range(-3, 4):
                for dx in range(-3, 4):
                    x = np.roll(np.roll(ass[j], dy, 0), dx, 1)
                    inter = (x & ass[i]).sum()
                    uniao = (x | ass[i]).sum()
                    melhor = max(melhor, inter / uniao)
            if melhor > 0.65:
                print(f"p. {i + 1} parece repetir a p. {j + 1}: coincidência {melhor:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
