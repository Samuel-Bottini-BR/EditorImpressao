"""Grava o texto-igual nos tres formatos com o relatorio.gravar do programa, pondo quebra de pagina antes dos prints grandes (sem ela o
PDF encolhe o print para caber no fim da pagina), e comprime as imagens do PDF, sem perda. Veio da conferencia das Filosofias. Uso, da raiz
da copia: gravar_relatorio.py <texto-igual.md> <rascunho>. Deixa no rascunho as paginas do PDF em imagem, para conferir."""
import os, re, sys; sys.path.insert(0, ".")
import fitz, relatorio
from pathlib import Path
from PIL import Image
QUEBRA = '<p style="page-break-before: always"></p>\n\n'
p, S = Path(sys.argv[1]), sys.argv[2]
t = p.read_text(encoding="utf-8").replace(QUEBRA, "")
t = re.sub(r"(?m)^(!\[[^\]]*\]\(prints/(01|02|03|04|07|08|09|10|11)-)", lambda m: QUEBRA + m[1], t)
for h in ("## As palavras trocadas", "## Até onde vai"): t = t.replace(h, QUEBRA + h)   # titulo que ficaria sozinho no pe da pagina
relatorio.gravar(t, p, "O texto digitado é igual ao livro impresso?")
q = p.with_suffix(".pdf"); d = fitz.open(q); tmp = S + "/m.pdf"; d.save(tmp, garbage=4, deflate=True, deflate_images=True); d.close()
q.write_bytes(Path(tmp).read_bytes()); d = fitz.open(q); P = []
for g in d:
    x = g.get_pixmap(dpi=75); P.append(Image.frombytes("RGB", (x.width, x.height), x.samples))
print(len(P), "paginas,", round(os.path.getsize(q) / 1e6, 1), "MB")
w, h = P[0].size
for k in range(0, len(P), 4):
    W = Image.new("RGB", (w * 4, h), "gray")
    for i, x in enumerate(P[k:k+4]): W.paste(x, (i * w, 0))
    W.save(f"{S}/rel{k//4}.png")
