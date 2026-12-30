"""O print da pergunta do item 1 (modelo do girar): o que acontece ao reabrir o livro com duas páginas em que uma ferramenta
do ScanTailor deu erro. As imagens são as de passos_com_erro.py (nada é desenhado aqui). Uso: montar_pergunta.py <pasta dos passos> <saida.png>"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

passos, saida = Path(sys.argv[1]), Path(sys.argv[2])


def pasta(nome):
    return sorted(p for p in passos.glob(nome + "-*") if (p / "dados").exists() and list((p / "dados").glob("*-reaberta.png")))[-1] / "dados"


PAGINAS = [("Palatino, página 66", "Preto e branco + Letras com a cor delas", pasta("letras_com_a_cor-palatino_p066"), "letras_com_a_cor"),
           ("Marial, página 7", "Preto e branco + jeito Sauvola do ScanTailor", pasta("jeito_do_scantailor-marial_p007"), "jeito_do_scantailor")]
FAIXAS = [("NA HORA DO ERRO", "a ferramenta falhou: a primeira página sai com a letra preta; a segunda, suja nas beiradas", "#1f5fa8", "com-erro"),
          ("REABRINDO O LIVRO: como é hoje (opção 2)", "as duas voltam do disco com o erro, todas as vezes", "#c96a12", "reaberta"),
          ("REABRINDO O LIVRO: opção 1", "o programa faz as duas de novo e elas saem certas, como no PDF", "#2c7a3f", "certa")]
F = lambda t, n=False: ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if n else "segoeui.ttf"), t)
L, A = 640, 470
folha = Image.new("RGB", (2 * L + 90, 110 + len(FAIXAS) * (A + 140)), "white")
d = ImageDraw.Draw(folha)
d.text((30, 18), "A página que saiu com erro de outra ferramenta", font=F(34, True), fill="black")
d.text((30, 64), "O alto de duas páginas. O erro foi posto de propósito; o resto é o programa de verdade.", font=F(22), fill="#333")
y = 110
for titulo, frase, cor, qual in FAIXAS:
    d.rectangle((0, y, folha.width, y + 76), fill=cor)
    d.text((30, y + 4), titulo, font=F(28, True), fill="white")
    d.text((30, y + 41), frase, font=F(21), fill="white")
    for n, (nome, opcoes, onde, passo) in enumerate(PAGINAS):
        im = Image.open(onde / f"{passo}-{qual}.png").convert("RGB")
        im = im.resize((L, round(im.height * L / im.width)), Image.LANCZOS).crop((0, 0, L, A))
        x = 30 + n * (L + 30)
        errada = qual != "certa"
        d.text((x, y + 82), nome, font=F(22, True), fill="#c00000" if errada else "black")
        d.text((x + d.textlength(nome, font=F(22, True)) + 12, y + 85), opcoes, font=F(18), fill="#444")
        folha.paste(im, (x, y + 114))
        d.rectangle((x, y + 114, x + L, y + 114 + A), outline="#c00000" if errada else "#2c7a3f", width=4)
    y += A + 140
folha.save(saida)
print(folha.size)
