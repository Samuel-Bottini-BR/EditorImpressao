"""Desenha, na foto da ferramenta Cortar de cada página, o retângulo para onde o calc_justo.py manda arrastar as alças
(vermelho = o alvo), num mosaico só, para eu olhar ANTES de arrastar. Continuação 3 (26/12).
Uso: python ver_alvos.py <saida.png> [depois]   ("depois": as fotos de depois do arrasto, sem desenhar nada)
Lê `justo/alvos.json` e `justo/tela-pNNN.png`; só lê. Seguro mudar: a largura de cada quadro.
"""
import json
import sys

from PIL import Image, ImageDraw, ImageFont

from lugares import RASCUNHO

J = RASCUNHO / "justo"
alvos = json.loads((J / "alvos.json").read_text(encoding="utf-8"))
depois = "depois" in sys.argv
fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 16)
cels = []
for n, a in sorted(alvos.items(), key=lambda kv: int(kv[0])):
    arq = J / f"{'depois' if depois else 'tela'}-p{int(n):03d}.png"
    if not arq.exists():
        continue
    im = Image.open(arq).convert("RGB")
    d = ImageDraw.Draw(im)
    if "alvo" in a and not depois:
        d.rectangle(a["alvo"], outline="red", width=2)
    f = a.get("folha", [400, 20, 810, 650])
    im = im.crop((f[0] - 12, f[1] - 12, f[2] + 12, f[3] + 12)).resize((270, int(270 * (f[3] - f[1] + 24) / (f[2] - f[0] + 24))))
    c = Image.new("RGB", (276, im.height + 22), "#444")
    c.paste(im, (3, 20))
    ImageDraw.Draw(c).text((4, 1), f"{n}  nota {a.get('nota')} {a.get('erro', '')}{' FIO DENTRO' if a.get('fio_dentro_do_alvo') else ''}", fill="yellow", font=fonte)
    cels.append(c)
col = 7
h = max(c.height for c in cels)
m = Image.new("RGB", (276 * col, h * ((len(cels) + col - 1) // col)))
for i, c in enumerate(cels):
    m.paste(c, ((i % col) * 276, (i // col) * h))
m.save(sys.argv[1])
print(sys.argv[1], m.size, len(cels))
