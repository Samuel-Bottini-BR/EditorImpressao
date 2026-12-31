"""Compara os JSON e os PDFs de pdf_igual.sh e monta uma imagem por página: antes, agora e os pontos diferentes (em vermelho)."""
import json, sys
from pathlib import Path
import cv2, fitz, numpy as np
from PIL import Image, ImageDraw, ImageFont
S = Path(sys.argv[1]); D = Path(sys.argv[2]); D.mkdir(exist_ok=True)
LEG = {"palatino_p066": "Palatino, p. 66: endireitada, cortada, limpa, com as gravuras. Preto e branco",
 "palatino_p067": "Palatino, p. 67: endireitada, cortada, limpa, com as gravuras. Preto e branco",
 "graduale_p221": "Graduale, p. 221: endireitada, cortada, limpa, com as gravuras. Preto e branco",
 "siebmacher_p009": "Siebmacher, p. 9: endireitada, cortada, limpa, com as gravuras e as Margens iguais. Mágico pro",
 "marial_p007": "Marial, p. 7: endireitada, cortada, limpa. Mágico pro",
 "escola_p035": "Na escola de Jesus, p. 35: endireitada, cortada, limpa, com as gravuras. Mágico pro",
 "boecio": "Boécio, o livro todo: endireitado, cortado, limpo, com as gravuras. Mágico pro"}
def ler(pdf, n):
    d = fitz.open(pdf); im = d[n].get_images(full=True)[0]; pm = fitz.Pixmap(d, im[0])
    if pm.n > 3 or pm.colorspace is None: pm = fitz.Pixmap(fitz.csRGB, pm)
    a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width*pm.n].reshape(pm.height, pm.width, pm.n)
    return np.repeat(a, 3, 2) if pm.n == 1 else a[:, :, :3].copy()
f = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 24)
for nome, leg in LEG.items():
    if not (S/f"{nome}-agora.json").exists(): continue
    a, b = (json.loads((S/f"{nome}-{q}.json").read_text(encoding="utf-8"))["paginas"] for q in ("antes", "agora"))
    dif = [k for k in sorted(set(a) | set(b), key=int) if a.get(k) != b.get(k)]
    print(f"{nome}: {len(a)} páginas antes, {len(b)} agora, diferentes {len(dif)} {dif}")
    n = 9 if nome == "boecio" else 0
    x, y = (ler(S/f"{q}-{nome}"/f"{nome}.pdf", n) for q in ("antes", "agora"))
    m = (x != y).any(2) if x.shape == y.shape else None
    z = np.full_like(y, 255)
    if m is not None: z[m] = (220, 0, 0)
    print("   pontos diferentes na foto:", "tamanho diferente" if m is None else int(m.sum()), x.shape)
    ims = [Image.fromarray(v) for v in (x, y, z)]
    ims = [i.resize((620, round(i.height*620/i.width)), Image.LANCZOS) for i in ims]
    q = Image.new("RGB", (3*640+20, ims[0].height+110), "white"); d = ImageDraw.Draw(q)
    d.text((20, 10), leg + (" (na foto, a página 10)" if n else "") + ". Tirado do PDF.", font=f, fill="black")
    for i, (im, t, c) in enumerate(zip(ims, ("ANTES do conserto", "AGORA", "pontos diferentes: nenhum" if m is not None and not m.any() else "DIFERENTES"), ((30,80,180),(0,120,50),(120,120,120)))):
        d.text((20+i*640, 50), t, font=f, fill=c); q.paste(im, (20+i*640, 90)); d.rectangle((19+i*640, 89, 20+i*640+620, 90+im.height), outline=c, width=2)
    q.save(D/f"{nome}.png")
