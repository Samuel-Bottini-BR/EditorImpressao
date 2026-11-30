# -*- coding: utf-8 -*-
"""Roda conferir.py, poe o resultado no fim de inventario.md e gera inventario.html (so grava nesta pasta)."""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); PASTA = os.path.dirname(AQUI); RAIZ = os.path.dirname(os.path.dirname(PASTA))
sys.path.insert(0, RAIZ)
import relatorio
r = subprocess.run([sys.executable, "-X", "utf8", "-I", os.path.join(AQUI, "conferir.py")], capture_output=True, env=dict(os.environ, PYTHONIOENCODING="utf8"))
res = r.stdout.decode("utf8")
caminho = os.path.join(PASTA, "inventario.md")
md = open(caminho, encoding="utf8").read()
md = md.split("\n## Resultado da conferência")[0].rstrip("\n")
md += "\n\n## Resultado da conferência (scripts/conferir.py)\n\n" + "\n".join("- " + l for l in res.strip().splitlines()) + "\n"
open(caminho, "w", encoding="utf8", newline="\n").write(md)
h = relatorio.montar_html(md, "Inventário da junção dos ramos")
css = "<style>table{display:block;overflow-x:auto;font-size:12px}td,th{word-break:break-word;vertical-align:top}</style>"
h = h.replace("</head>", css + "</head>", 1)
open(os.path.join(PASTA, "inventario.html"), "w", encoding="utf8").write(h)
print(res); sys.exit(r.returncode)
