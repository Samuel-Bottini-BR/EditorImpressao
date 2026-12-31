"""Item 5: o tempo e a memória em 30 páginas seguidas da *Escola de Jesus*, e o tamanho do que iria no instalador.

    python medir.py tempo     30 fotos do PDF (só lido) -> Tesseract (um hOCR só) -> recode_pdf (um PDF só), cada um medido à parte
    python medir.py tamanho   soma os arquivos no disco e apertados (zip); nas peças do Python, só as que o recode_pdf carregou

O que entra na conta do tamanho é o que o programa deles **abriu** de verdade (`sys.modules` no fim de uma rodada), não a lista do pip,
que traz peças que ele não usa. Seguro mudar: PRIMEIRA e QUANTAS. Os resultados vão para TESTE/medidas.jsonl."""
from __future__ import annotations

import io
import json
import re
import sys
import zipfile
from pathlib import Path

import lugares as L
from passar import LINGUA, Medidor, esperar_memoria, ferramenta

LIVRO = L.ACERVO / "Na escola de Jesus - Catecismo explicado com imagens..pdf"
PRIMEIRA, QUANTAS, DPI = 29, 30, 200
FOTOS = L.TESTE / "imagens-30"
PY = Path(r"C:\Users\fotog\AppData\Local\Programs\Python\Python312")
FORA_DO_PYTHON = {"test", "site-packages", "idlelib", "tkinter", "turtledemo", "ensurepip", "__pycache__", "lib2to3", "Doc", "tcl", "include",
                  "libs", "Scripts", "share"}


def guardar(r: dict) -> None:
    print(json.dumps(r, ensure_ascii=False, indent=1))
    with open(L.TESTE / "medidas.jsonl", "a", encoding="utf8") as f:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")


def tempo() -> None:
    import fitz
    import psutil
    FOTOS.mkdir(exist_ok=True)
    fotos = []
    with fitz.open(LIVRO) as d:
        for n in range(PRIMEIRA, PRIMEIRA + QUANTAS):
            imgs = d[n - 1].get_images()
            assert len(imgs) == 1 and not imgs[0][1], f"página {n}: não é uma foto só"
            fotos.append(FOTOS / f"escola-{n:03d}.png")
            fitz.Pixmap(d, imgs[0][0]).save(fotos[-1])
    esperar_memoria()
    antes = {"livre_gb": round(psutil.virtual_memory().available / 1e9, 1), "processador_ocupado": psutil.cpu_percent(3)}
    lista = FOTOS / "lista.txt"
    lista.write_text("\n".join(str(f) for f in fotos), "utf8")
    r = ferramenta(lista, "escola-30", DPI, LINGUA["escola"], pilha=FOTOS / "escola-*.png")
    with fitz.open(L.SAIDAS / "escola-30-ia.pdf") as d:
        paginas = len(d)
    guardar({"medida": "tempo", "paginas": paginas, "antes": antes, **r, "ocr_por_pagina": round(r["ocr_s"] / paginas, 2),
             "recode_por_pagina": round(r["recode_s"] / paginas, 2)})


def soma(arquivos) -> dict:
    """MB no disco e MB apertados (zip), dos arquivos dados."""
    bruto, z = 0, io.BytesIO()
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as arq:
        for i, f in enumerate(arquivos):
            bruto += f.stat().st_size
            arq.write(f, f"{i}{f.suffix}")
    return {"mb": round(bruto / 1e6, 1), "mb_apertado": round(len(z.getbuffer()) / 1e6, 1)}


def arvore(pasta: Path, fora=frozenset({"__pycache__"})):
    return [f for f in pasta.rglob("*") if f.is_file() and not set(f.relative_to(pasta).parts[:-1]) & set(fora) and f.suffix != ".pyc"]


def pecas_abertas() -> list[str]:
    """Os nomes de primeiro nível, no site-packages, que o recode_pdf abriu ao fazer a página 41."""
    codigo = ("import sys,runpy,atexit;atexit.register(lambda:print('ABERTAS='+'|'.join(sorted({str(getattr(m,'__file__','') or '')"
              " for m in list(sys.modules.values())}))));sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')")
    m = Medidor([L.PY312, "-c", codigo, L.RECODE, "--from-imagestack", L.TESTE / "imagens" / "escola-041.png", "--hocr-file",
                 L.SAIDAS / "escola-041-ocr.hocr", "--dpi", DPI, "--mask-compression", "ccitt", "-J", "pillow", "--tmp-dir", L.TESTE / "tmp",
                 "-o", L.TESTE / "tmp" / "pecas.pdf"])
    linha = re.search(r"ABERTAS=(.*)", m.texto).group(1).strip()
    return sorted({Path(p.split("site-packages")[1].strip("\\/")).parts[0] for p in linha.split("|") if "site-packages" in p})


def tamanho() -> None:
    sp = L.TESTE / "venv312" / "Lib" / "site-packages"
    nomes = pecas_abertas()
    # as pastas <peça>.libs guardam as DLLs da peça
    usados = [n for n in nomes] + [p.name for p in sp.glob("*.libs") if p.name[:-5].lower() in {n.lower() for n in nomes}]
    if any("fitz" in n or "pymupdf" in n for n in nomes):
        usados += [n for n in ("pymupdf", "fitz") if n not in usados and (sp / n).exists()]
    arq = [f for n in usados for f in (arvore(sp / n) if (sp / n).is_dir() else [sp / n])]
    por_peca = {n: round(sum(f.stat().st_size for f in (arvore(sp / n) if (sp / n).is_dir() else [sp / n])) / 1e6, 1) for n in usados}
    tess = [L.TESSERACT, *L.TESSERACT.parent.glob("*.dll")]
    partes = {"python": arvore(PY, FORA_DO_PYTHON), "ferramenta_e_pecas": arq + [L.RECODE], "tesseract": tess,
              "linguas": [f for f in L.TESSDATA.glob("*.traineddata") if f.stem != "osd"]}
    r = {k: soma(v) for k, v in partes.items()}
    r["total"] = {c: round(sum(r[k][c] for k in partes), 1) for c in ("mb", "mb_apertado")}
    # o instalador do programa já leva o Tesseract e seis línguas (empacotar.py): o que cresceria de verdade é só o resto
    novo = ("python", "ferramenta_e_pecas")
    r["so_o_que_ainda_nao_vai"] = {c: round(sum(r[k][c] for k in novo), 1) for c in ("mb", "mb_apertado")}
    guardar({"medida": "tamanho", **r, "linguas_quais": sorted(f.stem for f in partes["linguas"]), "por_peca_mb": por_peca,
             "site_packages_inteiro_mb": round(sum(f.stat().st_size for f in arvore(sp)) / 1e6, 1)})


if __name__ == "__main__":
    {"tempo": tempo, "tamanho": tamanho}[sys.argv[1]]()
