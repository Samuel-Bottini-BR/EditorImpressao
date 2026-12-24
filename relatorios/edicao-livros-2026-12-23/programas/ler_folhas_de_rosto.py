"""Lê, em cada livro da planilha, o texto do começo e do fim, para achar a obra, o volume, o tomo e a parte (D-1106).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/ler_folhas_de_rosto.py

O que faz, só lendo (fitz.open, nunca grava nos livros):
  - para cada linha da planilha, o texto da camada de texto do PDF nas primeiras 30 páginas e nas últimas 8
    (os scans do Internet Archive, do Google Books e do ABBYY trazem o texto lido por OCR; os xerox não trazem);
  - o título e o assunto gravados no próprio PDF (metadados);
  - as linhas que citam volume, tomo, parte, livro, "fim", "índice" (em português, catalão, castelhano e latim).
Grava `saida_edicao3b/textos.json` ({ID: {"meta", "paginas": {n: texto}, "achados": [...]}}), fora do git.

O texto lido por OCR erra letras; ele serve para APONTAR a página da folha de rosto e o que ela diz. A conferência
de verdade é a imagem da página, aberta a olho (programa `folhas_de_rosto_em_imagem.py`).

Seguro mudar: quantas páginas se leem e as palavras procuradas. Arriscado: nada; não trocar por algo que salve o PDF.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

import fitz

PLANILHA = Path(r"D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv")
RAIZ = Path(__file__).resolve().parents[3]
SAIDA = RAIZ / "saida_edicao3b" / "textos.json"

INICIO = 30   # páginas lidas do começo
FIM = 8       # páginas lidas do fim

# Palavras que indicam volume, tomo ou parte, nas línguas dos livros da lista (português, catalão, castelhano, latim).
PALAVRAS_FORTES = re.compile(r"\b(volum|volume|volumen|vol\.|tom\b|tomo|tome|tomus|parte|part\b|pars)\b", re.I)


def ler_livro(caminho: Path) -> dict:
    """Devolve os metadados, o texto das páginas lidas e as linhas com palavras de volume/tomo/parte."""
    with fitz.open(caminho) as doc:
        n = doc.page_count
        meta = {k: v for k, v in (doc.metadata or {}).items() if v}
        quais = sorted(set(range(min(INICIO, n))) | set(range(max(0, n - FIM), n)))
        paginas: dict[int, str] = {}
        achados: list[str] = []
        for i in quais:
            try:
                texto = doc[i].get_text("text") or ""
            except Exception as e:  # página que não abre: anota e segue
                texto = f"<erro ao ler: {e!r}>"
            texto = re.sub(r"[ \t]+", " ", texto).strip()
            if texto:
                paginas[i + 1] = texto[:1500]
            for linha in texto.splitlines():
                if PALAVRAS_FORTES.search(linha) and len(linha) < 160:
                    achados.append(f"p{i + 1}: {linha.strip()}")
    return {"paginas_pdf": n, "meta": meta, "paginas": paginas, "achados": achados[:60]}


def main() -> int:
    linhas = list(csv.DictReader(PLANILHA.open(encoding="utf-8-sig")))
    resultado: dict[str, dict] = {}
    for ln in linhas:
        ident = ln["ID"]
        try:
            resultado[ident] = ler_livro(Path(ln["Caminho de entrada"]))
        except Exception as e:  # livro que não abre (o LUL-110 estragado): anota, não inventa
            resultado[ident] = {"erro": repr(e)}
        print(ident, len(resultado[ident].get("achados", [])), flush=True)
    SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
