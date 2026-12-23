"""Conferente dos 23 livros (22/12/2026): ficha de cada arquivo, so lendo.

Para cada ID pedido: caminho (da planilha), paginas, se tem texto por dentro,
e o tamanho da primeira pagina. Nada e gravado no livro.
Uso: python ficha.py LUL-039 LUL-080 ...
"""
import csv, sys, pymupdf

PLANILHA = r"D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv"

def caminhos():
    with open(PLANILHA, encoding="utf-8-sig") as f:
        return {r["ID"]: r["Caminho de entrada"] for r in csv.DictReader(f)}

if __name__ == "__main__":
    c = caminhos()
    for i in sys.argv[1:]:
        p = c[i]
        try:
            d = pymupdf.open(p)
            n = d.page_count
            com_texto = sum(1 for k in range(0, n, max(1, n // 20)) if len(d[k].get_text().strip()) > 50)
            print(f"{i}\t{n}\ttexto~{com_texto}/{len(range(0, n, max(1, n//20)))}\t{d[0].rect.width:.0f}x{d[0].rect.height:.0f}\t{p}")
        except Exception as e:
            print(f"{i}\tERRO {e}\t{p}")
