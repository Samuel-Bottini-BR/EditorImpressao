"""O print da pergunta do item 1 da ordem 2 (modelo do girar): onde fica o aviso da ferramenta que falhou. A tela é a de verdade
(foto_da_tela.py: Palatino, página 66, "Letras com a cor delas" falhando); O AVISO É MONTAGEM, desenhado aqui com as cores do
programa (ui/estilo.py), porque ainda não existe.
Na faixa "HOJE", o quadro "como devia sair" é o mesmo pedaço da mesma tela sem a falha (tela-certa.png).
Uso: montar_aviso.py <pasta com tela-com-erro.png e area.json> <pasta com tela-certa.png> <pasta de saída>"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

pasta, saida = Path(sys.argv[1]), Path(sys.argv[3])
certa = Image.open(Path(sys.argv[2]) / "tela-certa.png").convert("RGB")
tela = Image.open(pasta / "tela-com-erro.png").convert("RGB")
area = json.loads((pasta / "area.json").read_text(encoding="utf-8"))
PX, PY, PL, PA = area["pagina"]
FX, FY, FL, FA = area["faixa"]
FUNDO, BORDA, LARANJA = "#4A3E30", "#8E6A44", "#FFB26B"
VERMELHO = "#E01414"
TITULO = "“Letras com a cor delas” não funcionou na página 66"
MOTIVO = "Faltou memória no computador. Feche os programas que não estiver usando e tente de novo."


def F(t, n=False):
    return ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if n else "segoeui.ttf"), t)


def aviso(im, x, y, l, a, botoes):
    """A faixa do aviso; botoes: da direita para a esquerda, (texto, cor do fundo, cor da letra)."""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + l - 1, y + a - 1), 8, fill=FUNDO, outline=BORDA)
    d.text((x + 15, y + 6), TITULO, font=F(15, True), fill="white")
    d.text((x + 15, y + 28), MOTIVO, font=F(14), fill="#EDEDED")
    bx = x + l - 10
    for texto, fundo, letra in botoes:
        w = d.textlength(texto, font=F(13, True)) + 26
        d.rounded_rectangle((bx - w, y + a / 2 - 14, bx, y + a / 2 + 14), 5, fill=fundo)
        d.text((bx - w + 13, y + a / 2 - 10), texto, font=F(13, True), fill=letra)
        bx -= w + 8


def em_cima():
    """Opção 1: o aviso em cima da página, que encolhe o tanto dele; a faixa de baixo continua com o outro aviso da página."""
    im = tela.copy()
    a = 54
    pagina = tela.crop((PX + 480, PY, PX + 960, PY + PA))
    im.paste(im.getpixel((PX + 200, PY + 300)), (PX + 480, PY, PX + 960, PY + PA))
    nova = pagina.resize((round(480 * (PA - a) / PA), PA - a), Image.LANCZOS)
    im.paste(nova, (PX + 720 - nova.width // 2, PY + a))
    girar = tela.crop((1366, 46, 1482, 88))
    im.paste(im.getpixel((PX + 200, PY + 300)), (1366, 46, 1482, 88))
    im.paste(girar, (1366, 46 + a))
    aviso(im, PX, PY, PL, a, [("Tentar de novo", LARANJA, "#1A1A1A")])
    return im, (PX, PY, PX + PL - 1, PY + a)


def embaixo():
    """Opção 2: o aviso na faixa de baixo, no lugar do outro, que espera."""
    im = tela.copy()
    a = 54
    y = FY + FA - a
    aviso(im, FX, y, FL, a, [("próxima dúvida", "#454545", "#8A8A8A"), ("está certo", "#2F6FE0", "white"),
                            ("Tentar de novo", LARANJA, "#1A1A1A")])
    return im, (FX, y, FX + FL - 1, y + a)


FAIXAS = [
    ("HOJE", "A letra devia sair marrom, com a cor dela, e saiu preta. Nada na tela diz isso.", "#1f5fa8", (tela.copy(), None), "hoje"),
    ("OPÇÃO 1 (sugestão): o aviso em cima da página", "O outro aviso da página (“tem cor”) continua na faixa de baixo. Os dois se veem.",
     "#2c7a3f", em_cima(), "opcao-1"),
    ("OPÇÃO 2: o aviso na faixa de baixo", "Toma o lugar do “tem cor”, que só volta quando este sair.", "#c96a12", embaixo(), "opcao-2")]
L, A = tela.width, 682
folha = Image.new("RGB", (L, 118 + len(FAIXAS) * (A + 104)), "white")
d = ImageDraw.Draw(folha)
d.text((24, 12), "Uma ferramenta falhou nesta página: onde fica o aviso?", font=F(36, True), fill="black")
d.text((24, 64), "Palatino, página 66, em Preto e branco, com “Letras com a cor delas” ligada. A falha foi provocada; o aviso é montagem, "
       "ainda não existe.", font=F(22), fill="#333")
y = 112
for titulo, frase, cor, (im, onde), nome in FAIXAS:
    d.rectangle((0, y, L, y + 88), fill=cor)
    d.text((24, y + 4), titulo, font=F(32, True), fill="white")
    d.text((24, y + 50), frase, font=F(23), fill="white")
    im = im.crop((0, 0, L, A))
    if onde:
        ImageDraw.Draw(im).rounded_rectangle((onde[0] - 5, onde[1] - 5, onde[2] + 5, onde[3] + 4), 12, outline=VERMELHO, width=4)
    else:
        caneta = ImageDraw.Draw(im)
        caneta.ellipse((600, 160, 950, 325), outline=VERMELHO, width=4)
        im.paste(certa.crop((600, 160, 950, 325)), (1060, 160))
        caneta.rectangle((1059, 159, 1410, 325), outline="#5CC27A", width=3)
        caneta.text((1060, 126), "Como devia sair:", font=F(20, True), fill="#8FE0A6")
    im.save(saida / f"aviso-{nome}.png")
    folha.paste(im, (0, y + 90))
    y += A + 104
folha.save(saida / "aviso-resumo.png")
print(folha.size)
