# Vai a cada página de GUARDA["ver"] (números da tira, a partir de 1) e desenha a página como ela vai sair, com a
# mesma função da área de trabalho e do PDF (core.pipeline.renderizar_pagina, D-1041), num mosaico com o número e os
# avisos de cada uma. Para eu olhar as páginas do "Para revisar" (capa, em branco, tamanho diferente) antes de decidir
# tirar, deixar em branco ou outro filtro. Só olha. Continuação de 24/12.
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from core import pipeline as PL
p = J.projeto
c = J.tela_conferir
doc = fitz.open(p.caminho_entrada)
fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 16)
fonte_p = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 12)
figs = []
for n in GUARDA["ver"]:
    pg = p.paginas[n - 1]
    c.ir_para_pagina(n - 1)
    esperar(0.3)
    img, _m = PL.renderizar_pagina(doc, p, pg, dpi=GUARDA.get("dpi_mosaico", 45))
    arr = np.asarray(img)
    if arr.ndim == 3:
        arr = arr[..., ::-1]
    im = Image.fromarray(arr).convert("RGB")
    im.thumbnail((330, 440))
    cel = Image.new("RGB", (340, 480), "#888")
    cel.paste(im, ((340 - im.width) // 2, 36))
    d = ImageDraw.Draw(cel)
    estado = " TIRADA" if pg.apagada else (" BRANCO" if getattr(pg, "em_branco", False) else "")
    d.text((4, 2), f"p. {n} (folha {pg.folha + 1} {pg.metade}){estado}", fill="red", font=fonte)
    al = list(pg.alertas or []) + list(p.folhas[pg.folha].alertas or [])
    d.text((4, 20), ",".join(al)[:56], fill="black", font=fonte_p)
    figs.append(cel)
doc.close()
col = GUARDA.get("colunas", 6)
lin = (len(figs) + col - 1) // col
mos = Image.new("RGB", (col * 340, lin * 480), "white")
for i, f in enumerate(figs):
    mos.paste(f, ((i % col) * 340, (i // col) * 480))
dest = RAIZ / f"saida_edicao3b/conf/{GUARDA.get('nome','x')}-{GUARDA.get('rotulo','ver')}.png"
dest.parent.mkdir(parents=True, exist_ok=True)
mos.save(dest)
escreva("mosaico:", dest)
