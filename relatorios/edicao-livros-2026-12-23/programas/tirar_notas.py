"""Faz uma cópia de trabalho do livro SEM os comentários que um leitor pôs no PDF (o bilhete amarelo, a seta vermelha).

Por que existe (26/12): a cópia do Psicologia tem 3 comentários de leitor (dois bilhetes e uma seta em cima do número da
página 58). O programa desenha a página com eles, e no Preto e branco viram uma seta preta e dois quadradinhos impressos.
Não são do livro. Aqui só saem os comentários; a imagem da página fica igual, byte a byte (confere no fim).

Uso: python tirar_notas.py <nome>   (livros/<nome>.pdf → livros/<nome>-sem-notas.pdf; nunca grava por cima)
"""
import sys

import fitz

from lugares import LIVROS

nome = sys.argv[1]
de, para = LIVROS / f"{nome}.pdf", LIVROS / f"{nome}-sem-notas.pdf"
if para.exists():
    raise SystemExit(f"já existe: {para}")
d = fitz.open(de)
imagens = [[d.xref_stream_raw(i[0]) for i in p.get_images()] for p in d]
n = 0
for p in d:
    for a in list(p.annots() or []):
        p.delete_annot(a)
        n += 1
d.save(para)
e = fitz.open(para)
igual = [[e.xref_stream_raw(i[0]) for i in p.get_images()] for p in e] == imagens
print(f"{n} comentários tirados; páginas {len(d)} = {len(e)}; imagens iguais: {igual}; {para}")
