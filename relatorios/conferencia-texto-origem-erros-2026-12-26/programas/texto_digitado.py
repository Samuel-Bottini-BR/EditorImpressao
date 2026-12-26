"""Grava o texto do digitado, uma pagina por arquivo e um arquivo so. Uso: texto_digitado.py <digitado.pdf> <pasta>. So le o PDF.
(Copiado da conferencia das Filosofias.)"""
import fitz, sys, os
pdf, dest = sys.argv[1:]
os.makedirs(dest, exist_ok=True)
tudo = []
for i, g in enumerate(fitz.open(pdf)):
    t = g.get_text(sort=True)
    open(os.path.join(dest, f"d{i+1:03d}.txt"), "w", encoding="utf-8").write(t)
    tudo.append(f"\n[[{i+1}]]\n{t}")
open(os.path.join(dest, "tudo.txt"), "w", encoding="utf-8").write("".join(tudo))
