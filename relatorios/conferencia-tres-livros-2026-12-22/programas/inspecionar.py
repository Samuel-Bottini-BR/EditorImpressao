"""Lista, para cada PDF (editado e original), o numero de paginas, o tamanho de cada pagina em mm,
o giro gravado e as imagens de cada pagina. So le os PDFs."""
import sys, collections
import fitz
from livros import LIVROS

for chave, l in LIVROS.items():
    for lado in ("editado", "original"):
        d = fitz.open(l[lado])
        print(f"== {chave} {lado}: {d.page_count} paginas")
        tam = collections.Counter()
        for i, p in enumerate(d):
            w, h = p.rect.width * 25.4 / 72, p.rect.height * 25.4 / 72
            imgs = p.get_images(full=True)
            info = ";".join(f"{x[2]}x{x[3]}" for x in imgs)
            txt = len(p.get_text().strip())
            tam[(round(w), round(h))] += 1
            if "-v" in sys.argv:
                print(f"  p{i+1}: {w:.0f}x{h:.0f}mm rot={p.rotation} imgs={info} texto={txt}")
        print("  tamanhos:", dict(tam))
