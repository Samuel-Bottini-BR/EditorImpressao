"""Grava o relatório `conserto` nos três formatos (relatorio.gravar) e deixa o PDF legível e leve.

Dois cuidados que o relatorio.gravar não tem (ideias para a Lista de espera; ele não é meu para mudar):
- a foto que não cabe no resto da folha é ENCOLHIDA até caber: aqui cada foto começa folha nova, com o texto do livro em cima
  (a quebra vai no .md como <div>, que o HTML mostra sem efeito na tela);
- as fotos entram sem compressão (182 MB): o PDF é regravado comprimido e comparado, ponto por ponto, com o de antes.
Uso: python programas/gravar_relatorio.py   (da raiz da cópia)
"""
import os
import re
import sys
from pathlib import Path

import fitz

sys.path.insert(0, os.getcwd())
import relatorio

R = Path("relatorios/conserto-dos-livros-2026-12-26/conserto")
Q = '<div style="page-break-before: always"></div>\n\n'
t = R.with_suffix(".md").read_text(encoding="utf-8").replace(Q, "")
partes = re.split(r"(?m)^(?=## )", t)
novo = []
for p in partes:
    fotos = list(re.finditer(r"(?m)^!\[", p))
    if fotos:
        # a primeira foto fica logo depois do texto da seção, que abre a folha; da segunda em diante, folha nova
        for f in reversed(fotos[1:] if not p.startswith("## Defeitos") else fotos):
            p = p[:f.start()] + Q + p[f.start():]
        if not p.startswith("## Defeitos"):
            p = Q + p
    novo.append(p)
relatorio.gravar("".join(novo), R)
pdf, tmp = R.with_suffix(".pdf"), Path("saida_conserto/conserto-comprimido.pdf")
with fitz.open(pdf) as d:
    a = [p.get_pixmap(dpi=60).samples for p in d]
    d.save(tmp, garbage=4, deflate=True, deflate_images=True, deflate_fonts=True)
with fitz.open(tmp) as e:
    assert [p.get_pixmap(dpi=60).samples for p in e] == a, "o PDF comprimido não ficou igual"
os.replace(tmp, pdf)
print(len(a), "páginas;", round(pdf.stat().st_size / 1e6, 1), "MB")
