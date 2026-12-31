# O livro inteiro como vai sair (filtro, corte, sem as margens), em folhas de 60 páginas: conf/<nome>-inteiro-N.png. Só olha.
# Mais leve que o q_mosaico (não passa pela tela): serve para achar sombra que sobrou e corte errado antes do PDF. GUARDA["pags_inteiro"] = só estas.
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from core import pipeline as PL
p = J.projeto
doc = fitz.open(p.caminho_entrada)
F = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 18)
quer = GUARDA.get("pags_inteiro") or [i + 1 for i, q in enumerate(p.paginas) if not q.apagada]
for k in range(0, len(quer), 60):
    folha = Image.new("RGB", (12 * 212, 5 * 340), "#7a7a7a"); d = ImageDraw.Draw(folha)
    for j, n in enumerate(quer[k:k + 60]):
        a = np.asarray(PL.renderizar_pagina(doc, p, p.paginas[n - 1], dpi=60)[0])
        im = Image.fromarray(a[..., ::-1] if a.ndim == 3 else a).convert("RGB"); im.thumbnail((206, 314))
        x, y = (j % 12) * 212, (j // 12) * 340
        folha.paste(im, (x + 3, y + 22)); d.text((x + 4, y + 1), str(n), fill="yellow", font=F)
        esperar(0.01)
    arq = RASCUNHO / f"conf/{GUARDA['nome']}-inteiro-{k // 60 + 1}.png"; folha.save(arq); escreva(arq.name)
doc.close()
