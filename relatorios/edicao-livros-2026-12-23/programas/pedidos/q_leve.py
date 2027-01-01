# O livro inteiro como ele vai sair, num PDF leve (72 pontos), sem gastar os 12 minutos do PDF de verdade (continuação 6, 31/12).
# Serve para comparar os jeitos de cortar: o PDF leve e o mapa vão para saida_edicao3c/leve/, e o perdas.py compara com o
# original, como faz com o PDF de verdade. Usa a MESMA função da tela e do PDF (core.pipeline.renderizar_pagina, D-1041).
# Não muda nada no projeto. Não vale como conferência final: o PDF escolhido é processado e conferido inteiro.
# GUARDA: nome, variante e, se quiser só algumas páginas, "leve_so" (lista de números).
import io, json, time
import fitz
import numpy as np
from PIL import Image
from core import pipeline as PL
p = J.projeto
pasta = RASCUNHO / "leve"
pasta.mkdir(parents=True, exist_ok=True)
so = set(GUARDA.get("leve_so") or [])
GUARDA["leve_so"] = None
DPI_LEVE = 72
orig = fitz.open(p.caminho_entrada)
novo = fitz.open()
mapa = []
t0 = time.time()
for n, pg in enumerate(p.paginas, 1):
    if pg.apagada or (so and n not in so):
        continue
    img, _m = PL.renderizar_pagina(orig, p, pg, dpi=DPI_LEVE)
    a = np.asarray(img)
    if a.ndim == 3:
        a = a[..., ::-1]
    im = Image.fromarray(a).convert("RGB")
    b = io.BytesIO(); im.save(b, "JPEG", quality=80)
    f = novo.new_page(width=im.width / DPI_LEVE * 72, height=im.height / DPI_LEVE * 72)
    f.insert_image(f.rect, stream=b.getvalue())
    mapa.append([novo.page_count, pg.folha + 1, "branco" if getattr(pg, "em_branco", False) else getattr(pg.metade, "value", str(pg.metade))])
    if n % 20 == 0:
        esperar(0.02)
orig.close()
base = pasta / f"{GUARDA['nome']}-{GUARDA['variante']}"
novo.save(str(base) + ".pdf"); novo.close()
(pasta / f"{base.name}.json").write_text(json.dumps(mapa), encoding="utf-8")
escreva("páginas", len(mapa), "segundos", round(time.time() - t0), str(base) + ".pdf")
