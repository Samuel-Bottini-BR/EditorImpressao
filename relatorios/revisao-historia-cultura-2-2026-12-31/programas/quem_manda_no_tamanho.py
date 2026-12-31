"""Qual pagina deu o tamanho da folha do livro nas Margens iguais. Le uma COPIA do projeto.json e o scan, e chama a medida do proprio programa
(core.pipeline.tamanho_da_pagina_pronta); nao grava nada. Rodar da raiz da copia do projeto.
Uso: python quem_manda_no_tamanho.py <copia do projeto.json> <o.pdf> <saida.csv> [folha inicial] [folha final]"""
import json, sys, csv, pathlib
sys.path.insert(0, str(pathlib.Path.cwd()))
from modelos import Projeto
from core import pipeline
from core.pdf_io import abrir_pdf, pagina_para_array
pr = Projeto.de_dicionario(json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')))
doc = abrir_pdf(sys.argv[2]); de, ate = int(sys.argv[4]) if len(sys.argv) > 4 else 1, int(sys.argv[5]) if len(sys.argv) > 5 else 999
at = pr.paginas_ativas; fa, img, L = None, None, []
for i, pg in enumerate(at):
    f = pr.folhas[pg.folha]
    if not de <= pg.folha + 1 <= ate: continue
    if fa != f.indice: img, fa = pagina_para_array(doc, f.indice, dpi=pr.qualidade_dpi), f.indice
    (w, h), c = pipeline.tamanho_da_pagina_pronta(img, f, pg, pr, doc)
    k = 25.4 / pr.qualidade_dpi; L.append((i + 1, pg.folha + 1, round(w*k, 1), round(h*k, 1), round(c[0], 3), round(c[1], 3)))
csv.writer(open(sys.argv[3], 'w', newline='')).writerows(L)
print('mais largas', sorted(L, key=lambda x: -x[2])[:6]); print('mais altas', sorted(L, key=lambda x: -x[3])[:6])
