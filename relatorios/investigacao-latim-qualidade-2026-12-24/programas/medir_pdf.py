"""Mede, em cada página de um PDF, o tamanho declarado e os pontos de cada imagem.

Uso: python medir_pdf.py <pdf> [<pdf> ...] [--json saida.json] [--paginas N]

Para cada página: o tamanho que o PDF declara (cm), cada imagem desenhada nela (largura x altura em pontos da imagem,
o filtro de compressão, se é máscara), o retângulo onde ela é desenhada e a resolução de verdade
(pontos da imagem / polegadas em que ela é desenhada). No fim, um resumo por livro.

Só lê; não grava nada no PDF.
"""
from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

import fitz  # PyMuPDF


def medir_pagina(doc: fitz.Document, i: int) -> dict:
    pag = doc[i]
    r = pag.rect
    info = {
        "pagina": i + 1,
        "declarado_pt": [round(r.width, 2), round(r.height, 2)],
        "declarado_cm": [round(r.width / 72 * 2.54, 2), round(r.height / 72 * 2.54, 2)],
        "rotacao": pag.rotation,
        "userunit": None,
        "imagens": [],
    }
    # UserUnit (PDF 1.6): multiplica o tamanho da página. MuPDF não aplica no rect.
    try:
        uu = doc.xref_get_key(pag.xref, "UserUnit")
        if uu and uu[0] != "null":
            info["userunit"] = uu[1]
    except Exception:
        pass
    for img in pag.get_images(full=True):
        xref, smask, w, h, bpc, cs, alt, nome, filtro = img[:9]
        try:
            rects = pag.get_image_rects(xref)
        except Exception:
            rects = []
        desenho = rects[0] if rects else None
        d = {
            "xref": xref,
            "px": [w, h],
            "bpc": bpc,
            "cor": cs,
            "filtro": filtro,
            "smask": smask,
        }
        if desenho is not None and desenho.width > 0 and desenho.height > 0:
            d["desenhada_cm"] = [round(desenho.width / 72 * 2.54, 2), round(desenho.height / 72 * 2.54, 2)]
            d["dpi"] = [round(w / (desenho.width / 72), 1), round(h / (desenho.height / 72), 1)]
        info["imagens"].append(d)
    return info


def medir(caminho: str, max_paginas: int | None = None) -> dict:
    doc = fitz.open(caminho)
    n = doc.page_count
    idx = range(n) if not max_paginas else range(min(n, max_paginas))
    paginas = [medir_pagina(doc, i) for i in idx]
    # resumo: a imagem de mais pontos de cada página
    tam = [tuple(p["declarado_cm"]) for p in paginas]
    maiores = []
    dpis = []
    for p in paginas:
        if p["imagens"]:
            m = max(p["imagens"], key=lambda d: d["px"][0] * d["px"][1])
            maiores.append(tuple(m["px"]))
            if "dpi" in m:
                dpis.append(m["dpi"][0])
    resumo = {
        "arquivo": caminho,
        "paginas": n,
        "produtor": doc.metadata.get("producer", ""),
        "criador": doc.metadata.get("creator", ""),
        "tamanho_mais_comum_cm": max(set(tam), key=tam.count) if tam else None,
        "imagem_mais_comum_px": max(set(maiores), key=maiores.count) if maiores else None,
        "imagens_por_pagina_mais_comum": statistics.mode([len(p["imagens"]) for p in paginas]) if paginas else 0,
        "dpi_mediana": statistics.median(dpis) if dpis else None,
        "dpi_min": min(dpis) if dpis else None,
        "dpi_max": max(dpis) if dpis else None,
    }
    doc.close()
    return {"resumo": resumo, "paginas": paginas}


def main(argv: list[str]) -> int:
    saida = None
    maxp = None
    arquivos = []
    it = iter(argv)
    for a in it:
        if a == "--json":
            saida = next(it)
        elif a == "--paginas":
            maxp = int(next(it))
        else:
            arquivos.append(a)
    tudo = []
    for a in arquivos:
        m = medir(a, maxp)
        tudo.append(m)
        r = m["resumo"]
        print(f"\n== {Path(a).name}")
        for k, v in r.items():
            if k != "arquivo":
                print(f"   {k}: {v}")
        # mostra 3 páginas de exemplo com todas as imagens
        for p in m["paginas"][:: max(1, len(m["paginas"]) // 3)][:3]:
            print(f"   p.{p['pagina']}: {p['declarado_cm']} cm, userunit={p['userunit']}")
            for d in p["imagens"]:
                print(f"      img {d['px']} bpc={d['bpc']} {d['cor']} {d['filtro']} smask={d['smask']} "
                      f"desenhada={d.get('desenhada_cm')} dpi={d.get('dpi')}")
    if saida:
        Path(saida).write_text(json.dumps(tudo, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
