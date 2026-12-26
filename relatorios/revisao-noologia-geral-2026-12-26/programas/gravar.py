"""Grava um .md desta pasta tambem em .html e .pdf, com o relatorio.gravar do projeto. Uso (da raiz): gravar.py <nome sem .md>"""
import os, sys
sys.path.insert(0, os.getcwd())
import relatorio
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), sys.argv[1])
print(relatorio.gravar(open(p + ".md", encoding="utf-8").read(), p))
# O relatorio.gravar guarda as imagens sem comprimir (o erros.pdf deu 49 MB): aqui o PDF e' regravado com compressao sem perda.
import fitz
d = fitz.open(p + ".pdf"); d.save(p + "-c.pdf", garbage=4, deflate=True, deflate_images=True, deflate_fonts=True); d.close()
os.replace(p + "-c.pdf", p + ".pdf"); print(os.path.getsize(p + ".pdf") // 1024, "KB")
