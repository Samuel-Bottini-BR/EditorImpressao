"""As fotos da ferramenta Cortar (justo/tela-pNNN.png) com uma régua em pontos da tela por cima, para eu ler onde o texto começa e
acaba e escrever o alvo à mão (alvo_absoluto abaixo). Uso:
    python grade_da_tela.py ver <saida.png> <pág> [<pág> ...]
    python grade_da_tela.py por <pág>:<esq>,<cima>,<dir>,<baixo> [...]     (pontos da tela; grava no justo/alvos.json)
Depois, `rodar.py arrastar <nome>`. Nasceu na Ontologia (31/12): páginas em que o calc_justo não acha o texto por causa da mancha."""
import json
import sys

from PIL import Image, ImageDraw

from lugares import RASCUNHO

arq = RASCUNHO / "justo/alvos.json"
a = json.loads(arq.read_text(encoding="utf-8"))
if sys.argv[1] == "ver":
    cels = []
    for n in sys.argv[3:]:
        x0, y0, x1, y1 = a[n]["folha"]
        im = Image.open(RASCUNHO / f"justo/tela-p{int(n):03d}.png").convert("RGB").crop((x0, y0, x1, y1))
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        for x in range(x0 // 20 * 20 + 20, x1, 20):
            d.line(((x - x0) * 2, 0, (x - x0) * 2, im.height), fill=(255, 120, 120) if x % 100 else (255, 0, 0))
            if x % 40 == 0:
                d.text(((x - x0) * 2 + 1, 1), str(x), fill="blue")
        for y in range(y0 // 20 * 20 + 20, y1, 20):
            d.line((0, (y - y0) * 2, im.width, (y - y0) * 2), fill=(255, 120, 120) if y % 100 else (255, 0, 0))
            d.text((1, (y - y0) * 2 + 1), str(y), fill="blue")
        if a[n].get("alvo"):                      # o alvo de agora, em verde
            v = a[n]["alvo"]
            d.rectangle([(v[0] - x0) * 2, (v[1] - y0) * 2, (v[2] - x0) * 2, (v[3] - y0) * 2], outline=(0, 170, 0), width=3)
        d.text((im.width // 2, 14), f"p. {n}", fill=(0, 130, 0))
        cels.append(im)
    m = Image.new("RGB", (sum(c.width + 8 for c in cels), max(c.height for c in cels)), "white")
    x = 0
    for c in cels:
        m.paste(c, (x, 0)); x += c.width + 8
    m.save(sys.argv[2]); print(m.size)
else:
    for t in sys.argv[2:]:
        n, v = t.split(":")
        f = a[n]["folha"]
        v = [int(k) for k in v.split(",")]
        a[n].update(alvo=[max(v[0], f[0]), max(v[1], f[1]), min(v[2], f[2]), min(v[3], f[3])], nota=1.0, fio_dentro_do_alvo=False)
        a[n].pop("erro", None)
        print(n, a[n]["alvo"], "folha", f)
    arq.write_text(json.dumps(a, indent=0), encoding="utf-8")
