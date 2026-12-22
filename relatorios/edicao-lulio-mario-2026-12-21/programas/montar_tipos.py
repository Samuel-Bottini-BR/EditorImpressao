"""Agrupa os 208 livros da planilha em tipos de PDF (a partir de saida_teste/classificacao.json) e escreve a tabela.

Uso: python montar_tipos.py   (depois de classificar.py)

O tipo é o que muda o CAMINHO da edição no programa (as etapas e o filtro), não o assunto do livro:
  A  scan com o fundo separado (camadas, como os do Internet Archive): o programa pergunta "Quer tirar o fundo?";
  B  scan em tons de cinza ou cor, uma página por folha, sem camadas;
  C  scan já em preto e branco puro (cada ponto preto ou branco: Google Books, xerox), uma página por folha;
  D  scan com duas páginas por folha (folha deitada com a dobra no meio): precisa Dividir;
  E  texto digitado (o PDF nasceu no computador, sem scan): não há o que limpar;
  F  o que sobra (misto, não abriu), para olhar à mão.
Cada livro ganha também as marcas que mudam detalhes: deitado (girar), colorido, com figuras, resolução baixa,
papel amarelado, repetido na lista.

Para o "tem camadas" vale a regra do próprio programa (core/camadas.pdf_tem_camadas, só lendo o PDF), e não uma
conta minha: é ela que decide se o programa vai perguntar do fundo.

Grava `saida_teste/tipos.json` (os livros com o tipo) e imprime um resumo; o relatório é escrito à mão a partir dele.
"""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))

from core.camadas import pdf_tem_camadas  # noqa: E402

ENTRADA = RAIZ / "saida_teste" / "classificacao.json"
SAIDA = RAIZ / "saida_teste" / "tipos.json"


def tipo_do_livro(reg: dict) -> tuple[str, list[str]]:
    f = reg.get("ficha") or {}
    base = f.get("tipo_base")
    marcas = []
    # Resolução: pelos pontos da imagem de UMA página (na folha com duas páginas, a metade), porque o tamanho que o
    # PDF diz da página às vezes é inventado (PDFs com 72 dpi e página de 50 cm). Menos de 1000 pontos de largura
    # numa página de livro (uns 15 cm) é menos de ~170 dpi: a letra pequena já sai serrilhada.
    px = reg.get("px_largura")
    if px and "dividir" in f.get("forma", ""):
        px = px / 2
    if px and px < 1000:
        marcas.append("resolução baixa")
    if f.get("papel") == "amarelado":
        marcas.append("papel amarelado")
    if f.get("colorido"):
        marcas.append("colorido")
    if f.get("tem_figura"):
        marcas.append("com figuras")
    forma = f.get("forma", "")
    if "girar" in forma:
        marcas.append("deitado (girar)")
    if "a conferir" in forma:
        marcas.append("folha deitada a conferir")
    if base == "texto digitado":
        return "E", marcas
    if base != "scan":
        return "F", marcas
    if reg.get("camadas_programa"):
        return "A", marcas
    if "dividir" in forma:
        return "D", marcas
    if f.get("bitonal"):
        return "C", marcas
    return "B", marcas


def resolucao_de_verdade(caminho: str) -> dict:
    """A resolução do scan pela MAIOR imagem que cobre a página (num PDF com camadas há duas imagens do tamanho da
    página: o fundo, pequeno, e a letra, grande; a classificação pegava a primeira). Lê 3 páginas, sem desenhar."""
    import fitz

    with fitz.open(caminho) as doc:
        n = doc.page_count
        dpis, pxs = [], []
        for i in sorted({n // 4, n // 2, (3 * n) // 4}):
            if not (0 <= i < n):
                continue
            pg = doc[i]
            r = pg.cropbox
            for info in pg.get_image_info():
                bx = fitz.Rect(info["bbox"]) & r
                if bx.is_empty or bx.width * bx.height < 0.8 * r.width * r.height:
                    continue
                w = info.get("width", 0)
                if pg.rotation in (90, 270):     # a página girada: a largura que se vê é a altura da imagem
                    w = info.get("height", 0)
                    bx = fitz.Rect(bx.y0, bx.x0, bx.y1, bx.x1)
                pxs.append(w)
                dpis.append(w / (bx.width / 72))
        if not dpis:
            return {"dpi_real": None, "px_largura": None}
        return {"dpi_real": int(round(max(dpis))), "px_largura": int(max(pxs))}


def impressao_digital(caminho: str) -> str:
    """Tamanho do arquivo + o primeiro e o último MB: arquivos iguais com nomes diferentes dão o mesmo valor."""
    import hashlib
    import os

    tam = os.path.getsize(caminho)
    h = hashlib.sha1(str(tam).encode())
    with open(caminho, "rb") as f:
        h.update(f.read(1 << 20))
        if tam > (1 << 20):
            f.seek(max(0, tam - (1 << 20)))
            h.update(f.read(1 << 20))
    return h.hexdigest()[:16]


def familia(reg: dict) -> str:
    prod = (reg.get("produtor") or "").lower()
    for chave, nome in (("internet archive", "Internet Archive"), ("luradocument", "LuraDocument"),
                        ("google books", "Google Books"), ("ghostscript", "Ghostscript (scanner/xerox)"),
                        ("abbyy", "ABBYY FineReader"), ("word", "Word"), ("distiller", "Acrobat Distiller"),
                        ("pdfium", "PDFium"), ("paper capture", "Acrobat Paper Capture")):
        if chave in prod:
            return nome
    return reg.get("produtor") or "(sem nome)"


def main() -> int:
    regs = json.loads(ENTRADA.read_text(encoding="utf-8"))
    for r in regs:
        if "erro" in r:
            continue
        r.update(resolucao_de_verdade(r["caminho"]))
        if r.get("ficha"):
            r["ficha"]["dpi"] = r["dpi_real"]
        r["impressao"] = impressao_digital(r["caminho"])
        r["familia"] = familia(r)
    por_titulo = collections.defaultdict(list)
    for r in regs:
        if "erro" not in r:
            try:
                r["camadas_programa"] = bool(pdf_tem_camadas(r["caminho"]))
            except Exception as erro:  # noqa: BLE001
                r["camadas_programa"] = None
                r["erro_camadas"] = str(erro)
        r["tipo"], r["marcas"] = tipo_do_livro(r)
        por_titulo[(r["autor"], r["titulo_normal"][:60])].append(r["ID"])
    por_arquivo = collections.defaultdict(list)
    for r in regs:
        por_arquivo[r.get("impressao")].append(r["ID"])
    for r in regs:
        irmaos = [i for i in por_titulo[(r["autor"], r["titulo_normal"][:60])] if i != r["ID"]]
        r["mesmo_titulo"] = irmaos
        r["mesmo_arquivo"] = [i for i in por_arquivo[r.get("impressao")] if i != r["ID"]] if r.get("impressao") else []
    SAIDA.write_text(json.dumps(regs, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    cont = collections.Counter((r["autor"], r["tipo"]) for r in regs)
    for k, v in sorted(cont.items()):
        print(v, k)
    print("com o mesmo título de outro:", sum(1 for r in regs if r["mesmo_titulo"]))
    print("arquivo igual a outro da lista:", sum(1 for r in regs if r["mesmo_arquivo"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
