"""As duas imagens do relatorio, no modelo do projeto (azul = hoje, verde = com a conta feita uma vez so), a partir dos
recortes de comparar.py. Nada e redesenhado: so a moldura e a legenda.

Uso: python figuras.py PASTA_DAS_IMAGENS"""
import comum  # noqa: F401

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

CAMINHO = "endireitada, cortada, com a gravura procurada"
FIGURAS = [
    ("escola_p035-magico_pro-fundo_pronto.png", "relatorio-borda-da-gravura.png",
     f"Na escola de Jesus, página 35, Mágico pro ({CAMINHO})", "SEM o Melhorar a mais na página inteira"),
    ("palatino_p066-magico_pro-sem_ida_e_volta.png", "relatorio-juntar-cor.png",
     f"Palatino, página 66, Mágico pro ({CAMINHO})", "COM dois passos de cor juntos"),
]


def fonte(tamanho: int):
    return ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", tamanho)


def main() -> None:
    pasta = Path(sys.argv[1])
    for origem, destino, titulo, depois in FIGURAS:
        tira = np.array(Image.open(pasta / origem).convert("RGB"))[34:]
        lado = (tira.shape[1] - 16) // 3
        partes = [tira[:, i * (lado + 8):i * (lado + 8) + lado] for i in range(3)]
        faixas = [("HOJE", (33, 90, 170)), (depois, (30, 125, 60)), ("Onde muda (em vermelho)", (150, 40, 40))]
        folha = Image.new("RGB", (3 * lado + 4 * 14, tira.shape[0] + 104), "white")
        desenho = ImageDraw.Draw(folha)
        desenho.text((14, 12), titulo, font=fonte(22), fill="black")
        for i, (parte, (nome, cor)) in enumerate(zip(partes, faixas, strict=True)):
            x = 14 + i * (lado + 14)
            desenho.rectangle((x, 50, x + lado - 1, 84), fill=cor)
            desenho.text((x + 10, 54), nome, font=fonte(18), fill="white")
            folha.paste(Image.fromarray(parte), (x, 90))
        folha.save(pasta / destino)
        print(destino, folha.size)


if __name__ == "__main__":
    main()
