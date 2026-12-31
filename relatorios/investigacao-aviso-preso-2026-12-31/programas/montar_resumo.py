"""montar_resumo.py: prints/resumo.png, no modelo do girar (uma faixa por situação), a partir das fotos de na_pagina_de_verdade.py."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

P = Path(__file__).resolve().parent.parent / "prints"
FONTE = lambda n, forte=False: ImageFont.truetype(f"C:/Windows/Fonts/{'segoeuib' if forte else 'segoeui'}.ttf", n)  # noqa: E731
FAIXAS = [
    ("1-botao-apagado.png", (38, 90, 170), "1. O botão ainda está apagado",
     "A imagem da direita ainda está vindo. Clicar agora não faz nada. Foi aqui que o teste clicou."),
    ("2-botao-aceso.png", (196, 104, 20), "2. O botão acendeu",
     "A imagem da direita chegou. O aviso continua, porque o clique de antes não valeu. Agora o clique vale."),
    ("3-o-aviso-saiu.png", (30, 125, 60), "3. Clicou com o botão aceso: o aviso saiu", "As letras da esquerda ganharam a cor delas."),
    ("4-preso-sem-o-arquivo.png", (160, 35, 35), "O outro caso: o arquivo do livro saiu do lugar",
     "20 segundos depois do clique, a página não abre mais. O botão fica apagado, e “atualizando...” não acaba."),
]
ALTO, CORTE, TOPO = 78, 330, 108
tela = Image.new("RGB", (1280 + 40, TOPO + len(FAIXAS) * (ALTO + CORTE + 22)), "white")
d = ImageDraw.Draw(tela)
d.text((20, 12), "O aviso da janela “Ver de perto”, com o “comparar” ligado", font=FONTE(32, True), fill=(20, 20, 20))
d.text((20, 60), "Marial, página 7 do arquivo, no Preto e branco com “Letras com a cor delas”. O erro foi posto de propósito.",
       font=FONTE(20), fill=(70, 70, 70))
y = TOPO
for nome, cor, titulo, frase in FAIXAS:
    d.rectangle((20, y, 1300, y + ALTO), fill=cor)
    d.text((34, y + 4), titulo, font=FONTE(27, True), fill="white")
    d.text((34, y + 43), frase, font=FONTE(20), fill="white")
    foto = Image.open(P / nome).convert("RGB").crop((0, 0, 1280, CORTE))
    tela.paste(foto, (20, y + ALTO))
    if not nome.startswith("3"):
        d.ellipse((20 + 1118, y + ALTO + 50, 20 + 1274, y + ALTO + 114), outline=(255, 40, 40), width=4)
    d.rectangle((20, y, 1300, y + ALTO + CORTE), outline=cor, width=4)
    y += ALTO + CORTE + 22
tela.save(P / "resumo.png")
