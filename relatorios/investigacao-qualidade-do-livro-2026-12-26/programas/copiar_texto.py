"""Simulação: livro de texto digitado com a página copiada como está (sem virar imagem) e margens de 1 cm por fora.
Uso: python copiar_texto.py <original.pdf> <saida.pdf>   (10 primeiras páginas a partir da 30)"""
import sys, time, os, json
import fitz
o = fitz.open(sys.argv[1]); s = fitz.open(); m = 72 / 2.54; t = time.perf_counter()
for i in range(29, 39):
    r = o[i].rect; p = s.new_page(width=r.width + 2 * m, height=r.height + 2 * m)
    p.show_pdf_page(fitz.Rect(m, m, m + r.width, m + r.height), o, i)
s.save(sys.argv[2], garbage=3, deflate=True)
print(json.dumps({"segundos": round(time.perf_counter() - t, 2), "MB": round(os.path.getsize(sys.argv[2]) / 1e6, 2), "texto_selecionavel": len(fitz.open(sys.argv[2])[4].get_text().split())}))
