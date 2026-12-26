"""Grava um .md desta pasta tambem em .html e .pdf, com o relatorio.gravar do projeto. Uso (da raiz): gravar.py <nome sem .md>"""
import os, sys
sys.path.insert(0, os.getcwd())
import relatorio
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), sys.argv[1])
print(relatorio.gravar(open(p + ".md", encoding="utf-8").read(), p))
