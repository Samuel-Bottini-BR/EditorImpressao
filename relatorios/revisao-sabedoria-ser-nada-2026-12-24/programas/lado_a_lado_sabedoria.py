"""Uma imagem por página dos dois volumes editados: a metade da folha do original à esquerda, a página editada à
direita, na mesma escala. Só lê os PDFs.

A ligação (achada olhando as folhas de contato e conferida em cada imagem): as metades do scan em ordem, folha 1
esquerda = metade 1, folha 1 direita = metade 2...; volume I p. N = metade N + 3 (saíram a capa, folha 1, e a metade em
branco da folha 2); volume II p. N = metade N + 233. As folhas 5 e 118 (folhas de rosto, foto de uma página só) também
foram cortadas em duas pelo programa. O corte de cada folha vem de metades.csv (metades_do_original.py); a metade vai com
6% a mais para o lado da lombada.
Uso: python lado_a_lado_sabedoria.py <pasta com orig.pdf, v1.pdf, v2.pdf, metades.csv> <pasta-saida> [dpi=85]
"""
import sys, os, csv
import fitz
from PIL import Image, ImageDraw, ImageFont

def render(p, dpi):
    pix = p.get_pixmap(dpi=dpi, alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)

def main(pasta, saida, dpi=85):
    dpi = int(dpi)
    os.makedirs(saida, exist_ok=True)
    cortes = {int(r["folha"]): float(r["corte"]) for r in csv.DictReader(open(os.path.join(pasta, "metades.csv")))}
    o = fitz.open(os.path.join(pasta, "orig.pdf"))
    f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 18)
    cache = {}
    for vol, desloc in (("v1", 3), ("v2", 233)):
        d = fitz.open(os.path.join(pasta, vol + ".pdf"))
        for n in range(1, d.page_count + 1):
            h = n + desloc; folha = (h + 1) // 2; lado = "esquerda" if h % 2 else "direita"
            if folha not in cache:
                cache.clear(); cache[folha] = render(o[folha - 1], dpi)
            im = cache[folha]; w, alt = im.size; c = int(cortes[folha] * w); x = int(w * .06)
            om = im.crop((0, 0, min(w, c + x), alt)) if lado == "esquerda" else im.crop((max(0, c - x), 0, w, alt))
            e = render(d[n - 1], dpi)
            e2 = Image.new("RGB", (e.width + 4, e.height + 4), (150, 150, 150)); e2.paste(e, (2, 2))
            H = max(om.height, e2.height) + 30
            tela = Image.new("RGB", (om.width + e2.width + 30, H), (90, 90, 90))
            tela.paste(om, (0, 30)); tela.paste(e2, (om.width + 30, 30))
            dr = ImageDraw.Draw(tela)
            dr.text((6, 4), f"ORIGINAL folha {folha}, {lado}", fill=(255, 255, 160), font=f)
            dr.text((om.width + 34, 4), f"VOL {'I' if vol == 'v1' else 'II'} p. {n}  ({e.width}x{e.height})",
                    fill=(160, 255, 160), font=f)
            tela.save(os.path.join(saida, f"{vol}_p{n:03d}.png"))

if __name__ == "__main__":
    main(*sys.argv[1:])
