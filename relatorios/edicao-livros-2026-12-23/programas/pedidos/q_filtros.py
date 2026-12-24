# Compara os filtros numa página, de perto, na letra menor (passo b da ordem): desenha a página GUARDA["fpag"] em cada
# filtro com a mesma função que a tela cheia dos filtros e os cartões usam (core.pipeline.renderizar_com_filtro, sem
# mudar a página) e junta, lado a lado, o mesmo pedaço ampliado (GUARDA["fzoom"] = x0, y0, x1, y1 em frações da
# página), sem suavizar. Só olha. Continuação de 24/12 (o anterior usava a tela cheia e lado_a_lado_filtros.py; aqui a
# mesma imagem, sem abrir a janela, para gastar menos).
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from core import pipeline as PL
p = J.projeto
n = GUARDA["fpag"]
pg = p.paginas[n - 1]
J.tela_conferir.ir_para_pagina(n - 1); esperar(0.5)
filtros = [("original", "Original"), ("preto_e_branco", "Preto e branco"), ("melhorar", "Melhorar"),
           ("magico_pro", "Mágico pro")]
if p.tem_camadas:
    filtros.append(("tirar_fundo", "Tirar o fundo"))
doc = fitz.open(p.caminho_entrada)
fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 18)
cols = []
for chave, nome in filtros:
    img, _m = PL.renderizar_com_filtro(doc, p, pg, chave, dpi=p.qualidade_dpi)
    arr = np.asarray(img)
    if arr.ndim == 3:
        arr = arr[..., ::-1]
    im = Image.fromarray(arr).convert("RGB")
    x0, y0, x1, y1 = GUARDA["fzoom"]
    w, h = im.size
    pedaco = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    pedaco = pedaco.resize((pedaco.width * 2 // 2, pedaco.height * 2 // 2), Image.NEAREST)
    cel = Image.new("RGB", (pedaco.width, pedaco.height + 28), "white")
    cel.paste(pedaco, (0, 28))
    ImageDraw.Draw(cel).text((4, 4), nome, fill="red", font=fonte)
    cols.append(cel)
doc.close()
W = sum(c.width for c in cols) + 6 * len(cols)
H = max(c.height for c in cols)
mos = Image.new("RGB", (W, H), "#666")
x = 0
for c in cols:
    mos.paste(c, (x, 0)); x += c.width + 6
dest = RAIZ / f"saida_edicao3b/comparar/{GUARDA.get('nome','x')}-filtros-p{n:03d}.png"
dest.parent.mkdir(parents=True, exist_ok=True)
mos.save(dest)
escreva("filtros:", dest, mos.size)
