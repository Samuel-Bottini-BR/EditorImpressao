"""Passa 4 páginas de um PDF pronto pelo "Montar para imprimir" (livreto, tudo de fábrica) com "Imprimir como imagem" ligado e desligado.
Uso: python montar_imprimir.py <pdf> <primeira página> <pasta de saída>"""
import os, sys, time
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
os.environ["LOCALAPPDATA"] = str(RAIZ / "_tmp" / "dados"); os.environ["QT_QPA_PLATFORM"] = "offscreen"
sys.path.insert(0, str(RAIZ))
import fitz
from core import impressao
pasta = Path(sys.argv[3]); pasta.mkdir(parents=True, exist_ok=True)
p = int(sys.argv[2])
with fitz.open(sys.argv[1]) as d, fitz.open() as n:
    n.insert_pdf(d, from_page=p - 1, to_page=p + 2); n.save(pasta / "entrada.pdf")
for imagem in (True, False):
    o = impressao.OpcoesDeImpressao(); o.como_imagem = imagem
    s = pasta / ("como_imagem.pdf" if imagem else "sem_imagem.pdf"); t = time.time()
    impressao.montar_para_impressao(pasta / "entrada.pdf", s, o)
    with fitz.open(s) as d:
        print(imagem, round(time.time() - t, 1), "s", s.stat().st_size, [(q.get_images()[0][2:6], len(q.get_images())) for q in d], [round(v / 72 * 2.54, 1) for v in d[0].rect[2:]])
