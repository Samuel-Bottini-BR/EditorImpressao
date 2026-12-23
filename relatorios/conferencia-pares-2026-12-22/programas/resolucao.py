"""Conferente (22/12/2026): tamanho em pontos da imagem escaneada da pagina (a maior imagem da pagina) e
pontos por polegada, numa pagina do meio. So le. Uso: python resolucao.py ID [ID...]"""
import sys, pymupdf
from ficha import caminhos
c = caminhos()
for ident in sys.argv[1:]:
    d = pymupdf.open(c[ident]); p = d[d.page_count // 2]
    imgs = p.get_images(full=True)
    if not imgs:
        print(ident, "sem imagem"); continue
    x = max(imgs, key=lambda t: t[2] * t[3])
    bb = p.get_image_bbox(x)
    dpi = x[2] / (bb.width / 72) if bb.width else 0
    print(f"{ident}: imagem {x[2]}x{x[3]}, cor {x[5]}, ~{dpi:.0f} pontos por polegada no tamanho da pagina do PDF")
