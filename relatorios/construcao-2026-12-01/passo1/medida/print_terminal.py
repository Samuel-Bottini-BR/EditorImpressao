"""Desenha o texto do terminal (commit barrado) numa imagem, com título."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
texto = Path(sys.argv[1]).read_text(encoding="utf-8").rstrip("\n").splitlines()
titulo = ["Cópia descartável do projeto, porteiro ligado só nela (Git Bash, 01/12/2026):",
          "um commit com um erro já conhecido (schtasks em core/, K01) é BARRADO e nada é gravado."]
fonte = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 20)
negrito = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
alt = 28; larg = 1500
img = Image.new("RGB", (larg, 30 + alt * (len(titulo) + len(texto)) + 40), "#1e1e1e")
d = ImageDraw.Draw(img)
y = 15
for l in titulo:
    d.text((20, y), l, font=negrito, fill="#7fd47f"); y += alt
y += 12
for l in texto:
    cor = "#ff6b6b" if ("barr" in l or l.strip().startswith("K01")) else "#e0e0e0"
    d.text((20, y), l, font=fonte, fill=cor); y += alt
img.save(sys.argv[2])
