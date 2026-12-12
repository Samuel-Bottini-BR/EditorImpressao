"""Print-resumo (modelo do girar) da pagina grande contra o PDF: dois casos de prints/grande/ (lidos da
pasta dada), faixa laranja = na tela, faixa verde = no PDF, com o que olhar circulado em vermelho."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ORIG = Path(sys.argv[1]); SAIDA = Path(__file__).resolve().parent / "prints"
F = lambda t, b=False: ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf" if b else r"C:\Windows\Fonts\segoeui.ttf", t)
def ler(n):
    return cv2.cvtColor(cv2.imdecode(np.fromfile(str(ORIG / n), np.uint8), 1), cv2.COLOR_BGR2RGB)
# nome, titulo, recorte (x, y, l, a) em pontos da tela, circulos (cx, cy, rx, ry) em fracao do recorte, frases
CASOS = [
 ("escola-p41-melhorar", "Na escola de Jesus, página 41, filtro Melhorar", (180, 1012, 340, 64),
  [(0.54, .345, .31, .17)], "NA TELA: faltam letras (\"Chegou ao f m a t a va dade\")", "NO PDF: as letras estão lá (\"Chegou ao fim a tua vaidade!\")"),
 ("marial-p7-preto_e_branco", "Marial, página 7, filtro Preto e branco", (640, 1075, 380, 130),
  [(0.812, .5, .06, .47)], "NA TELA: a margem está quase limpa", "NO PDF: aparecem pontos e pedaços de letra da folha de trás"),
]
L = 1500
faixas = []
for nome, titulo, (x, y, l, a), circ, fr_t, fr_p in CASOS:
    t, p = ler(nome + "-tela.png"), ler(nome + "-pdf.png")
    h, w = t.shape[:2]
    p = cv2.resize(p, (w, h), interpolation=cv2.INTER_AREA)
    cab = Image.new("RGB", (L, 60), "white"); ImageDraw.Draw(cab).text((20, 10), titulo, font=F(30, True), fill="black"); faixas.append(cab)
    for img, cor, frase in ((t, (214, 110, 20), fr_t), (p, (30, 130, 60), fr_p)):
        alt = int((L - 40) * a / l)
        q = Image.fromarray(cv2.resize(img[y:y + a, x:x + l], (L - 40, alt), interpolation=cv2.INTER_CUBIC))
        d = ImageDraw.Draw(q)
        for cx, cy, rx, ry in circ:
            d.ellipse([(cx - rx) * (L - 40), (cy - ry) * alt, (cx + rx) * (L - 40), (cy + ry) * alt], outline=(220, 0, 0), width=6)
        f = Image.new("RGB", (L, alt + 76), "white"); fd = ImageDraw.Draw(f)
        fd.rectangle([0, 0, L, 56], fill=cor); fd.text((20, 8), frase, font=F(28, True), fill="white"); f.paste(q, (20, 66)); faixas.append(f)
topo = Image.new("RGB", (L, 110), "white"); d = ImageDraw.Draw(topo)
d.text((20, 10), "A página grande não mostra o que sai no PDF", font=F(38, True), fill="black")
d.text((20, 62), "Livro recém-aberto, só o filtro escolhido. O mesmo pedaço da mesma página, na tela e no PDF.", font=F(24), fill=(70, 70, 70))
tudo = [topo] + faixas
fim = Image.new("RGB", (L, sum(i.height for i in tudo)), "white"); yy = 0
for i in tudo:
    fim.paste(i, (0, yy)); yy += i.height
fim.save(SAIDA / "resumo-pagina-grande.png"); print(fim.size)
