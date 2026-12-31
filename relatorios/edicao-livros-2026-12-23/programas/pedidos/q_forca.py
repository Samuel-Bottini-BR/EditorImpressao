# Compara os ajustes do Preto e branco (força do preto, jeito, luz) numa página, de perto (31/12, Dicionário: pedaço borrado do scan). Desenha a
# página GUARDA["fpag"] numa CÓPIA da configuração dela, com a mesma função da tela (core.pipeline.renderizar_com_filtro);
# a página de verdade não muda. GUARDA["jeitos"] = lista de (nome, {campo da página: valor}); GUARDA["fzoom"] = x0, y0, x1, y1 em frações. Só olha.
import copy
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from core import pipeline as PL
p = J.projeto
pg = p.paginas[GUARDA["fpag"] - 1]
doc = fitz.open(p.caminho_entrada)
fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 18)
cels = []
for chave, nome, campos in [("original", "no livro", {})] + [("preto_e_branco", a, b) for a, b in GUARDA["jeitos"]]:
    c = copy.deepcopy(pg)
    campos = dict(campos)
    chave = campos.pop("filtro", chave)      # outro filtro em vez do Preto e branco
    for k, v in campos.items():
        assert hasattr(c, k), k
        setattr(c, k, v)
    img, _m = PL.renderizar_com_filtro(doc, p, c, chave, dpi=p.qualidade_dpi)
    a = np.asarray(img)
    if a.ndim == 3:
        a = a[..., ::-1]
    im = Image.fromarray(a).convert("RGB")
    x0, y0, x1, y1 = GUARDA["fzoom"]
    w, h = im.size
    im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    cel = Image.new("RGB", (im.width + 6, im.height + 28), "white")
    cel.paste(im, (0, 28))
    ImageDraw.Draw(cel).text((4, 4), nome, fill="red", font=fonte)
    cels.append(cel)
doc.close()
col = 3
mos = Image.new("RGB", (col * cels[0].width, -(-len(cels) // col) * cels[0].height), "#666")
for i, c in enumerate(cels):
    mos.paste(c, ((i % col) * c.width, (i // col) * c.height))
dest = RASCUNHO / f"comparar/{GUARDA.get('nome','x')}-forca-p{GUARDA['fpag']:03d}.png"
mos.save(dest)
escreva("forca atual:", pg.forca_preto, dest, mos.size)
