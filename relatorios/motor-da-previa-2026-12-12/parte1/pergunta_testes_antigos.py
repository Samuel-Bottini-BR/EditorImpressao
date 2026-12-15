"""A imagem da pergunta sobre as provas antigas: Na escola de Jesus, pagina 41, Melhorar. Em cima (azul), o desenho
pequeno com que as provas antigas comparam a tela (110 pontos por polegada); embaixo (verde), o que a tela mostra agora:
a pagina do PDF diminuida. O mesmo pedaco, ampliado igual. So le uma copia da pagina (em _tmp)."""
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(RAIZ))
TMP = RAIZ / "_tmp"
os.environ["LOCALAPPDATA"] = str(TMP / "dados")
import cv2
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from core import automatico, etapas, pipeline as P
from core.motor_da_pagina import diminuir
from core.pdf_io import abrir_pdf, info_paginas
from modelos import Projeto

ACERVO = Path(r"D:\programas\EditorImpressao-arquivos\TESTES EDITOR DE IMPRESSAO\LIVROS PARA TESTE")
copia = TMP / "escola41.pdf"
if not copia.exists():
    with fitz.open(str(next(ACERVO.glob("Na escola*.pdf")))) as livro, fitz.open() as um:
        um.insert_pdf(livro, from_page=40, to_page=40)
        um.save(str(copia))


def desenhar(dpi):
    projeto = Projeto(caminho_entrada=str(copia), nome="p41")
    doc = abrir_pdf(str(copia))
    automatico.livro_leve(projeto, [(i.largura_pt, i.altura_pt) for i in info_paginas(doc)])
    pagina = projeto.paginas[0]
    pagina.filtro = "melhorar"
    etapas.marcar_mexida_a_mao(pagina, etapas.FILTRO)
    img, _ = P.renderizar_pagina(doc, projeto, pagina, dpi=dpi)
    doc.close()
    return img if img.ndim == 3 else cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)


pequena = desenhar(110)
do_pdf = diminuir(desenhar(300), 300, 110)
do_pdf = cv2.resize(do_pdf, (pequena.shape[1], pequena.shape[0]), interpolation=cv2.INTER_AREA)
dif = (np.abs(cv2.GaussianBlur(pequena, (3, 3), 0).astype(int) - cv2.GaussianBlur(do_pdf, (3, 3), 0)).max(axis=2) > 48)
h, w = dif.shape
lado_h, lado_w = 110, 420
soma = cv2.boxFilter(dif.astype(np.float32), -1, (lado_w, lado_h), normalize=False, borderType=cv2.BORDER_CONSTANT)
miolo = soma[lado_h // 2:h - lado_h // 2, lado_w // 2:w - lado_w // 2]
y, x = np.unravel_index(int(miolo.argmax()), miolo.shape)
corte = lambda a: cv2.resize(a[y:y + lado_h, x:x + lado_w], (lado_w * 3, lado_h * 3), interpolation=cv2.INTER_CUBIC)
fonte = lambda t, negrito=False: ImageFont.truetype(r"C:\Windows\Fonts\segoeui" + ("b" if negrito else "") + ".ttf", t)
tela = Image.new("RGB", (lado_w * 3 + 60, 2 * (lado_h * 3 + 90) + 130), "white")
p = ImageDraw.Draw(tela)
p.text((30, 14), "Com o que as provas antigas comparam a tela", font=fonte(34, True), fill="black")
p.text((30, 62), "Na escola de Jesus, página 41, inteira, filtro Melhorar. O mesmo pedaço, ampliado.", font=fonte(22), fill="#444")
alto = 110
for cor, titulo, frase, img in (
        ("#1f5fbf", "ANTES: o desenho pequeno", "é com este que as 10 provas antigas comparam a tela", pequena),
        ("#1c7d3c", "AGORA: a página do PDF, diminuída", "é esta que a tela passou a mostrar", do_pdf)):
    p.rectangle((20, alto, tela.width - 20, alto + 64), fill=cor)
    p.text((34, alto + 12), titulo, font=fonte(28, True), fill="white")
    p.text((560, alto + 18), frase, font=fonte(22), fill="white")
    tela.paste(Image.fromarray(cv2.cvtColor(corte(img), cv2.COLOR_BGR2RGB)), (30, alto + 70))
    recorte = dif[y:y + lado_h, x:x + lado_w].astype(np.uint8)
    juntas = cv2.dilate(recorte, np.ones((5, 9), np.uint8))
    n, _r, caixas, _c = cv2.connectedComponentsWithStats(juntas)
    for i in sorted(range(1, n), key=lambda i: -caixas[i][4])[:6]:
        cx, cy, cw, ch, _ = caixas[i]
        p.ellipse((30 + 3 * cx - 10, alto + 70 + 3 * cy - 10, 30 + 3 * (cx + cw) + 10, alto + 70 + 3 * (cy + ch) + 10),
                  outline="red", width=4)
    alto += lado_h * 3 + 90
tela.save(str(AQUI / "pergunta-testes-antigos.png"))
print(tela.size, round(100 * float(dif.mean()), 2))
