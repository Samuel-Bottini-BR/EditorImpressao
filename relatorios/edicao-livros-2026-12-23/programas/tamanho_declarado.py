"""Deixa todas as folhas de um PDF com o mesmo tamanho DECLARADO, sem tocar em nenhuma imagem (Pitágoras, 31/12/2026: 7 das 120 folhas
diziam ter 41 cm de largura e as outras 29,5, com o mesmo número de pontos; as "Margens iguais" aumentariam o livro todo por causa delas).
Uso: python tamanho_declarado.py <de.pdf> <para.pdf> <largura em pt> <folha,folha,...>. Grava um arquivo NOVO, nunca por cima, e confere que as
imagens de dentro são as mesmas, byte por byte. Arriscado: usar em folha que é mesmo maior (folha dobrável)."""
import hashlib
import sys
from pathlib import Path
import fitz

de, para, larg, folhas = sys.argv[1], Path(sys.argv[2]), float(sys.argv[3]), [int(n) for n in sys.argv[4].split(",")]
assert not para.exists(), "o arquivo novo já existe"
soma = lambda doc: [hashlib.md5(doc.xref_stream_raw(i[0])).hexdigest() for pg in doc for i in pg.get_images()]
d = fitz.open(de); antes = soma(d)
for n in folhas:
    pg = d[n - 1]; k = larg / pg.rect.width; novo = fitz.Rect(0, 0, larg, pg.rect.height * k)
    x = d.get_new_xref(); d.update_object(x, "<<>>")
    d.update_stream(x, b"q %.8f 0 0 %.8f 0 0 cm\n" % (k, k) + pg.read_contents() + b"\nQ")
    pg.set_contents(x); pg.set_mediabox(novo)
d.save(para, garbage=0); d.close()
d = fitz.open(para)
print("imagens iguais byte por byte:", soma(d) == antes, len(antes), "| tamanhos:", sorted({(round(p.rect.width), round(p.rect.height)) for p in d})[-3:])
