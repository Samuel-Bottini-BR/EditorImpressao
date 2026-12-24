"""Mede todos os arquivos da planilha (só lê): o tamanho de página que cada um declara e os pontos da imagem.

Uso: python varrer_planilha.py <planilha.csv> <saida.json>

Para cada arquivo diferente da coluna "Caminho de entrada" (cada um uma vez), olha 5 páginas (a primeira, 1/4, metade,
3/4 e a última): o tamanho declarado (cm) e a maior imagem da página (pontos). Os pontos por polegada são pela área
(raiz de pontos da imagem ÷ área da página em polegadas), para valer também quando a imagem está girada na página.
Não abre o PDF para escrita; não copia nada. Arquivo que não abre: anota o erro.
"""
from __future__ import annotations

import csv
import json
import statistics
import sys
from pathlib import Path

import fitz


def medir(caminho: str) -> dict:
    doc = fitz.open(caminho)
    n = doc.page_count
    idx = sorted({0, n // 4, n // 2, (3 * n) // 4, n - 1})
    larg, alt, dpis, imgs, produtor = [], [], [], [], doc.metadata.get("producer", "")
    for i in idx:
        p = doc[i]
        w, h = p.rect.width, p.rect.height
        larg.append(w / 72 * 2.54)
        alt.append(h / 72 * 2.54)
        ims = p.get_images(full=True)
        if not ims:
            continue
        m = max(ims, key=lambda x: x[2] * x[3])
        imgs.append((m[2], m[3]))
        dpis.append(((m[2] * m[3]) / ((w / 72) * (h / 72))) ** 0.5)
    doc.close()
    return {"paginas": n, "produtor": produtor,
            "largura_cm": round(statistics.median(larg), 1), "altura_cm": round(statistics.median(alt), 1),
            "imagem_px": list(max(set(imgs), key=imgs.count)) if imgs else None,
            "dpi": round(statistics.median(dpis)) if dpis else None}


def main() -> int:
    linhas = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
    por_arquivo: dict[str, list[str]] = {}
    for x in linhas:
        por_arquivo.setdefault(x["Caminho de entrada"], []).append(x["ID"])
    saida = []
    for caminho, ids in por_arquivo.items():
        item = {"ids": ids, "arquivo": caminho, "titulo": next(x["Título"] for x in linhas if x["ID"] == ids[0])}
        try:
            item.update(medir(caminho))
        except Exception as e:  # noqa: BLE001
            item["erro"] = f"{type(e).__name__}: {e}"
        saida.append(item)
        print(ids[0], item.get("largura_cm"), item.get("altura_cm"), item.get("imagem_px"), item.get("dpi"),
              item.get("erro", ""), flush=True)
    Path(sys.argv[2]).write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
