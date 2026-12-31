"""Todos os alvos do justo/alvos.json desenhados nas fotos, 24 por folha, no tamanho da tela (o ver_alvos.py põe tudo numa folha só e
encolhe). Serve para livro em que quase toda página é cortada à mão. Uso: python alvos_em_folhas.py <começo do nome da saída> [páginas]"""
import json
import sys

from PIL import Image, ImageDraw, ImageFont

from lugares import RASCUNHO

F = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 20)
a = json.loads((RASCUNHO / "justo/alvos.json").read_text(encoding="utf-8"))
ns = sorted((int(n) for n in a), key=int)
if len(sys.argv) > 2:
    ns = [n for n in ns if n in {int(x) for x in sys.argv[2].split(",")}]
for k in range(0, len(ns), 24):
    m = Image.new("RGB", (8 * 385, 3 * 640), "#555")
    for i, n in enumerate(ns[k:k + 24]):
        d = a[str(n)]
        im = Image.open(RASCUNHO / f"justo/tela-p{n:03d}.png").convert("RGB")
        if d.get("alvo"):
            v = d["alvo"]
            ImageDraw.Draw(im).rectangle([v[0] - 1, v[1] - 1, v[2] + 1, v[3] + 1], outline="red", width=1)
        f = d["folha"]
        x0 = max(f[0], (d["alvo"][2] if d.get("alvo") else f[2]) - 345)      # folha mais larga que o quadro: mostra em volta do alvo
        im = im.crop((x0 - 4, f[1] - 4, min(f[2] + 4, x0 + 376), f[3] + 4))
        x, y = (i % 8) * 385, (i // 8) * 640
        m.paste(im, (x, y + 20)); ImageDraw.Draw(m).text((x + 4, y), str(n), fill="yellow", font=F)
    m.save(f"{sys.argv[1]}-{k // 24 + 1:02d}.png")
print("folhas:", (len(ns) + 23) // 24)
