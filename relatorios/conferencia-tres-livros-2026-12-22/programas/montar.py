"""Monta, para cada pagina do livro editado, uma imagem com a pagina editada a esquerda e a pagina
correspondente do original a direita, na mesma altura, cada uma com moldura e legenda
(numero da pagina e tamanho em mm). So le os PDFs; grava as imagens na pasta de trabalho dada.

Uso: montar.py <livro> <pasta_saida> <mapa.json|1a1> [primeira] [ultima] [--metades]
  mapa.json: {"<pagina editada>": <pagina original>} (numeros a partir de 1).
  --metades: alem da pagina inteira, grava a metade de cima e a de baixo ampliadas (para letra pequena).
"""
import sys, json, os
import fitz
from PIL import Image, ImageDraw, ImageFont
from livros import LIVROS

ALT = 860          # altura de cada pagina na imagem, em pixels
FUNDO = (128, 128, 128)

def fonte(t=22):
    try:
        return ImageFont.truetype("arial.ttf", t)
    except OSError:
        return ImageFont.load_default()

def render(doc, n, alt):
    """Desenha a pagina n (a partir de 1) com a altura alt em pixels."""
    p = doc[n - 1]
    z = alt / p.rect.height
    pix = p.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)

def mm(doc, n):
    r = doc[n - 1].rect
    return f"{r.width*25.4/72:.0f}x{r.height*25.4/72:.0f} mm"

def par(ima, imb, rot_a, rot_b, margem=10, topo=34):
    w = ima.width + imb.width + 3 * margem
    h = max(ima.height, imb.height) + topo + margem
    tela = Image.new("RGB", (w, h), FUNDO)
    d = ImageDraw.Draw(tela)
    f = fonte()
    x = margem
    for im, rot in ((ima, rot_a), (imb, rot_b)):
        tela.paste(im, (x, topo))
        d.rectangle([x - 1, topo - 1, x + im.width, topo + im.height], outline=(255, 0, 0))
        d.text((x, 6), rot, fill=(255, 255, 0), font=f)
        x += im.width + margem
    return tela

def main():
    chave, saida, mapa = sys.argv[1], sys.argv[2], sys.argv[3]
    l = LIVROS[chave]
    de = fitz.open(l["editado"])
    do = fitz.open(l["original"])
    if mapa == "1a1":
        m = {i: i for i in range(1, de.page_count + 1)}
    else:
        m = {int(k): v for k, v in json.load(open(mapa, encoding="utf-8")).items()}
    a = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    b = int(sys.argv[5]) if len(sys.argv) > 5 else de.page_count
    metades = "--metades" in sys.argv
    os.makedirs(saida, exist_ok=True)
    for n in range(a, b + 1):
        o = m.get(n)
        ie = render(de, n, ALT)
        io = render(do, o, ALT) if o else Image.new("RGB", (400, ALT), (60, 60, 60))
        img = par(ie, io, f"EDITADO p.{n}  ({mm(de, n)})",
                  f"ORIGINAL p.{o}  ({mm(do, o)})" if o else "ORIGINAL: sem par")
        img.save(os.path.join(saida, f"{chave}-{n:03d}.png"))
        if metades:
            g = 2 * ALT
            ie2, io2 = render(de, n, g), (render(do, o, g) if o else None)
            for k, nome in ((0, "cima"), (1, "baixo")):
                ce = ie2.crop((0, k * ie2.height // 2 - (40 if k else 0), ie2.width, (k + 1) * ie2.height // 2 + (0 if k else 40)))
                co = io2.crop((0, k * io2.height // 2 - (40 if k else 0), io2.width, (k + 1) * io2.height // 2 + (0 if k else 40))) if io2 else Image.new("RGB", (400, ce.height), (60, 60, 60))
                par(ce, co, f"EDITADO p.{n} metade de {nome}", f"ORIGINAL p.{o} metade de {nome}").save(
                    os.path.join(saida, f"{chave}-{n:03d}-{nome}.png"))
        print(n, o, flush=True)

if __name__ == "__main__":
    main()
