"""Confere se cada linha do .md desta pasta esta no .pdf gravado (o gravador ja perdeu o fim de um texto sem avisar).
Uso (da raiz): pdf_inteiro.py <nome sem .md> ..."""
import os, re, sys, unicodedata
import fitz
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
so_letras = lambda s: re.sub(r"\W", "", unicodedata.normalize("NFKC", s))
for f in sys.argv[1:]:
    d = fitz.open(f"{R}/{f}.pdf"); x = so_letras("".join(p.get_text() for p in d))
    linhas = [l for l in open(f"{R}/{f}.md", encoding="utf-8").read().split("\n") if l.strip() and not l.startswith(("<div", "!["))]
    falta = [l for l in linhas if so_letras(re.sub(r"^\d+\. |[*`]", "", l)) not in x]
    print(f, len(d), "paginas;", len(linhas), "linhas; faltam no PDF:", falta)
