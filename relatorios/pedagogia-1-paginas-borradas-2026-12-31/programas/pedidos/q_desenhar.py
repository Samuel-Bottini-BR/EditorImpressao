# Desenha as páginas do programa GUARDA["cinza"] a 300 pontos, com a mesma função do PDF (renderizar_pagina), do jeito que
# estão e como a foto veio (uma cópia da página com o filtro Original; o projeto não muda), em
# conf/desenho/<página do PDF>-novo.png e -foto.png. Página do PDF = GUARDA["pdf_de"](página do programa): aqui, menos 3.
import copy
import cv2
import fitz
from core import pipeline as PL
pasta = CONF / "desenho"; pasta.mkdir(exist_ok=True)
doc = fitz.open(J.projeto.caminho_entrada)
def gravar(img, nome):
    ok, b = cv2.imencode(".png", img if img.ndim == 2 else cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
    assert ok; (pasta / nome).write_bytes(b.tobytes())
for n in GUARDA["cinza"]:
    pg = J.projeto.paginas[n - 1]
    novo, _m = PL.renderizar_pagina(doc, J.projeto, pg, dpi=300); gravar(novo, f"{n - 3}-novo.png")
    q = copy.deepcopy(pg); q.filtro, q.luz_igualar, q.gravuras_em_tons_de_cinza, q.selecao = "original", False, False, []
    foto, _m = PL.renderizar_pagina(doc, J.projeto, q, dpi=300); gravar(foto, f"{n - 3}-foto.png")
    escreva(n, "->", n - 3, novo.shape, foto.shape, int(novo.min()), int(novo.max()))
    app.processEvents() if "app" in globals() else None
doc.close()
