# Nas páginas GUARDA["fotos"] (fotografias num livro de texto em Preto e branco): Preto e branco (tecla 2) e, no painel
# "Filtro da página", a caixinha "Gravuras em tons de cinza" (só nesta página), como o Kaique. Depois desenha cada uma a
# 150 pontos com a mesma função do PDF (renderizar_pagina), num mosaico, e escreve as gravuras achadas. Continuação 4,
# Dicionário de pedagogia: assim a foto sai inteira e a legenda em preto; o "Melhorar" lava a parte clara da foto.
import fitz
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QCheckBox
from core import pipeline as PL
from ui.tela_conferir import PAINEL_FILTRO
c = J.tela_conferir
doc = fitz.open(J.projeto.caminho_entrada)
figs = []
for n in GUARDA["fotos"]:
    QTest.keyClick(c, Qt.Key_E); esperar(0.3)
    c.ir_para_pagina(n - 1); esperar(8, lambda: c.indice_pagina == n - 1); esperar(0.5)
    pg = J.projeto.paginas[n - 1]
    if pg.filtro != "preto_e_branco":
        QTest.keyClick(c, Qt.Key_2); esperar(1)
    c.paineis.abrir(PAINEL_FILTRO); esperar(0.8)
    cx = [w for w in J.findChildren(QCheckBox) if w.text() == "Gravuras em tons de cinza" and w.isVisible()]
    if not cx:
        escreva(f"p. {n}: a caixinha não está à vista"); continue
    if not cx[0].isChecked():
        cx[0].click(); esperar(1)
    if GUARDA.get("retangulo"):          # a foto em retângulo ("Esta página tem foto", ferramenta Marcar): sem comer a beirada clara
        QTest.keyClick(c, Qt.Key_R); esperar(2)
        if not c.caixa_tem_foto.isChecked():
            c.caixa_tem_foto.click(); esperar(3)
        QTest.keyClick(c, Qt.Key_E); esperar(0.3)
    img, _m = PL.renderizar_pagina(doc, J.projeto, pg, dpi=150)
    a = np.asarray(img); a = a[..., ::-1] if a.ndim == 3 else a
    figs.append((n, Image.fromarray(a).convert("RGB")))
    escreva(f"p. {n}: filtro {pg.filtro}, tons de cinza {pg.gravuras_em_tons_de_cinza}, gravuras achadas "
            f"{sum(1 for r in (pg.selecao or []) if r.get('tipo') == 'gravura')}")
doc.close()
fonte = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 20)
L, A = max(f.width for _, f in figs) + 12, max(f.height for _, f in figs) + 36
mos = Image.new("RGB", (4 * L, ((len(figs) + 3) // 4) * A), "#667")
for i, (n, f) in enumerate(figs):
    mos.paste(f, (i % 4 * L, i // 4 * A + 30))
    ImageDraw.Draw(mos).text((i % 4 * L + 6, i // 4 * A + 4), f"p. {n}", fill="yellow", font=fonte)
dest = CONF / f"{GUARDA.get('nome', 'x')}-fotos.png"
mos.save(dest); escreva("mosaico:", dest, mos.size)
