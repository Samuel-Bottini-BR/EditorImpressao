"""Separa um PDF editado que traz mais de um volume (ex.: "A sabedoria do ser e do nada, vols. I e II", um arquivo só na
planilha) em um PDF por volume, sem mexer em nenhuma página: só copia as páginas de cada faixa (PyMuPDF insert_pdf).
Por quê: D-1106/D-1109 ("se tiver mais de um volume também coloque uma pasta para cada volume").

Uso: python dividir_volumes.py <pdf editado> <saida1.pdf> <de-até> [<saida2.pdf> <de-até> ...]
Confere depois: cada saída abre, tem o número de páginas da faixa, e a soma das faixas é o PDF inteiro, sem sobra nem
repetição; se não bater, diz e devolve erro. Não substitui arquivo que já existe. Continuação de 24/12.
"""
import sys
from pathlib import Path
import fitz


def main(argv):
    orig = fitz.open(argv[0])
    pares = list(zip(argv[1::2], argv[2::2]))
    vistas = []
    for saida, faixa in pares:
        a, b = (int(x) for x in faixa.split("-"))
        if Path(saida).exists():
            print("PAREI: já existe", saida); return 2
        novo = fitz.open()
        novo.insert_pdf(orig, from_page=a - 1, to_page=b - 1)
        novo.save(saida, garbage=0, deflate=True)
        with fitz.open(saida) as d:
            ok = d.page_count == b - a + 1
        print(saida, b - a + 1, "páginas", "conferido" if ok else "NÃO CONFERE")
        if not ok:
            return 3
        vistas += list(range(a, b + 1))
    if sorted(vistas) != list(range(1, orig.page_count + 1)):
        print("AS FAIXAS NÃO COBREM O PDF INTEIRO SEM REPETIR"); return 4
    print("as faixas cobrem as", orig.page_count, "páginas, sem sobra nem repetição")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
