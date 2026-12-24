"""Compara, numa tabela curta, os PDFs dos jeitos de cortar de um livro (`saida_edicao3b/pdfs/<nome>-<variante>.pdf`):
páginas, tamanhos, papel amarelo ou cinza, páginas com risco preto (a `riscas.py`, preto forte de 3 cm ou mais) e com
fio perto da beirada (a `fio.py`, tinta cinza de 1,5 cm ou mais em pé nos 12% da beirada).

POR QUE EXISTE. A continuação 2 (24/12) faz os três jeitos em cada livro; rodar `conferir_pdf.py`, `riscas.py` e
`fio.py` em três PDFs por livro gasta conversa. Usa as mesmas contas desses programas (importadas, não copiadas).
Uso: python comparar_variantes.py <nome> [variantes, de fábrica sempre,semcorte,conteudo]
Só lê os PDFs. É triagem: a escolha é de olho, abrindo as páginas.
"""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

import fitz
import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from riscas import maior_trecho  # noqa: E402
from fio import maior_trecho_por_coluna  # noqa: E402

RAIZ = AQUI.parents[2]


def medir(pdf: Path) -> dict:
    doc = fitz.open(pdf)
    tam, riscas, fios, cinza = Counter(), [], [], []
    for i in range(doc.page_count):
        pg = doc[i]
        tam[(round(pg.rect.width / 72 * 2.54, 1), round(pg.rect.height / 72 * 2.54, 1))] += 1
        pix = pg.get_pixmap(dpi=100, colorspace=fitz.csGRAY, alpha=False)
        g = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
        m = int(3 / 2.54 * 100)
        if maior_trecho(g < 90, 0).max() >= m or maior_trecho(g < 90, 1).max() >= m:
            riscas.append(i + 1)
        k = max(1, int(g.shape[1] * 0.12))
        if max(maior_trecho_por_coluna(g[:, :k] < 170).max(), maior_trecho_por_coluna(g[:, -k:] < 170).max()) >= 1.5 / 2.54 * 100:
            fios.append(i + 1)
        claro = g[g >= np.percentile(g, 60)]
        if np.median(claro) < 229:  # o L < 90 da conferir_pdf.py, em cinza
            cinza.append(i + 1)
    return {"n": doc.page_count, "tam": tam, "riscas": riscas, "fios": fios, "cinza": cinza}


def main() -> int:
    nome = sys.argv[1]
    variantes = (sys.argv[2] if len(sys.argv) > 2 else "sempre,semcorte,conteudo").split(",")
    for v in variantes:
        pdf = RAIZ / "saida_edicao3b" / "pdfs" / f"{nome}-{v}.pdf"
        if not pdf.exists():
            print(f"{v}: não existe")
            continue
        r = medir(pdf)
        tams = ", ".join(f"{w}x{h} ({c})" for (w, h), c in r["tam"].most_common(4))
        print(f"{v}: {r['n']} págs; tamanhos {len(r['tam'])}: {tams}; papel cinza {len(r['cinza'])} {r['cinza'][:10]};"
              f" risco preto>=3cm {len(r['riscas'])}; fio>=1,5cm {len(r['fios'])}")
        if v == variantes[-1]:
            print(f"  {v} riscos: {r['riscas']}")
            print(f"  {v} fios: {r['fios']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
