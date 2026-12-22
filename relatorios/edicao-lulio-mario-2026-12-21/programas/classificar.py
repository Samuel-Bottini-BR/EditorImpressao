"""Classifica os 208 livros da planilha do Samuel por tipo de PDF, só lendo os arquivos.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-lulio-mario-2026-12-21/programas/classificar.py

Lê a planilha `D:\\programas\\Biblioteca Digital\\Listas para impressao\\Entrada do Editor - Lulio e Mario
Ferreira.csv` e abre cada PDF da coluna "Caminho de entrada" SÓ PARA LER (PyMuPDF, sem gravar nada no arquivo).
Grava o resultado em `saida_teste/classificacao.json` (fora do git), um registro por livro.

O que mede, em até 10 páginas espalhadas pelo livro (pulando as 2 primeiras e as 2 últimas, que costumam ser capa):
  - número de páginas; tamanho da página em cm; se a página está de pé ou deitada (largura > altura);
  - se é scan: a maior imagem da página cobre quase a página inteira; a resolução do scan (pontos da imagem
    divididos pelo tamanho da página em polegadas);
  - se há texto por cima (camada de texto do PDF: quantas letras o PyMuPDF lê na página);
  - se é texto digitado (o PDF nasceu no computador): muitas letras e nenhuma imagem cobrindo a página;
  - se tem camadas como os do Internet Archive (duas ou mais imagens grandes empilhadas na página);
  - a cor do papel (mediana dos pontos claros, em LAB: quanto mais b*, mais amarelado) e se há cor de verdade
    (fração de pontos saturados longe do tom do papel);
  - o sentido das linhas do texto (comparando o perfil das linhas com o das colunas numa miniatura): linha de
    pé (normal) ou de lado (página deitada, precisa girar);
  - se há duas páginas por folha: folha deitada com as linhas de pé e uma faixa sem tinta (ou a sombra da dobra)
    perto do meio, com tinta dos dois lados;
  - figuras: fração da página com manchas escuras grandes e cheias (gravura, esquema), na miniatura.

Seguro mudar: os limites (estão no topo). Arriscado: nada, o programa não grava nos livros (abre com fitz.open e
só lê); nunca trocar por algo que salve o PDF.
"""

from __future__ import annotations

import csv
import json
import re
import sys
import time
import unicodedata
from pathlib import Path

import cv2
import fitz
import numpy as np

PLANILHA = Path(r"D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv")
RAIZ = Path(__file__).resolve().parents[3]
SAIDA = RAIZ / "saida_teste" / "classificacao.json"

AMOSTRAS = 10          # páginas olhadas por livro
DPI_MINIATURA = 40     # resolução da miniatura para cor, sentido das linhas e dobra
COBRE = 0.80           # a imagem cobre >= 80% da página: é scan
LETRAS_TEXTO = 200     # páginas com >= 200 letras lidas têm camada de texto


def _normalizar(t: str) -> str:
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def _paginas_da_amostra(n: int) -> list[int]:
    if n <= 4:
        return list(range(n))
    ini, fim = 2, n - 3
    if fim <= ini:
        return list(range(n))
    k = min(AMOSTRAS, fim - ini + 1)
    return sorted(set(int(round(ini + i * (fim - ini) / max(1, k - 1))) for i in range(k)))


def _miniatura(pagina) -> np.ndarray:
    pix = pagina.get_pixmap(dpi=DPI_MINIATURA, colorspace=fitz.csRGB, alpha=False)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3).copy()


def _medidas_da_miniatura(rgb: np.ndarray) -> dict:
    """Cor do papel, cor de verdade, sentido das linhas, dobra no meio e figuras, numa miniatura RGB."""
    h, w = rgb.shape[:2]
    # tira 4% de cada beirada (sombra do scanner)
    mh, mw = max(1, int(h * 0.04)), max(1, int(w * 0.04))
    rgb = rgb[mh:h - mh, mw:w - mw]
    h, w = rgb.shape[:2]
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    L = lab[..., 0] * 100 / 255
    a = lab[..., 1] - 128
    b = lab[..., 2] - 128
    claro = L > np.percentile(L, 60)
    papel_L = float(np.median(L[claro])) if claro.any() else float(np.median(L))
    papel_b = float(np.median(b[claro])) if claro.any() else 0.0
    papel_a = float(np.median(a[claro])) if claro.any() else 0.0
    croma = np.sqrt((a - papel_a) ** 2 + (b - papel_b) ** 2)
    cor = float(((croma > 25) & (L > 15)).mean())

    cinza = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    _, tinta = cv2.threshold(cinza, 0, 1, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    tinta = tinta.astype(np.float32)
    frac_tinta = float(tinta.mean())
    # sentido das linhas: o perfil (média por linha / por coluna) varia mais na direção que corta as linhas
    perfil_linhas = tinta.mean(axis=1)
    perfil_colunas = tinta.mean(axis=0)

    def _variacao(p):
        p = p - cv2.GaussianBlur(p.reshape(-1, 1), (1, 31), 0).ravel()   # tira a tendência larga
        return float(np.std(p))

    var_l, var_c = _variacao(perfil_linhas), _variacao(perfil_colunas)
    sentido = "de pé" if var_l >= var_c * 1.15 else ("de lado" if var_c >= var_l * 1.15 else "?")

    # dobra no meio: entre 40% e 60% da largura, a coluna com menos tinta (ou a sombra escura cheia)
    meio = perfil_colunas[int(w * 0.40):int(w * 0.60)]
    esquerda = perfil_colunas[int(w * 0.10):int(w * 0.40)].mean() if w > 20 else 0
    direita = perfil_colunas[int(w * 0.60):int(w * 0.90)].mean() if w > 20 else 0
    vale = float(meio.min()) if meio.size else 1.0
    sombra = float(meio.max()) if meio.size else 0.0
    dobra = bool(meio.size and esquerda > 0.02 and direita > 0.02
                 and (vale < 0.35 * min(esquerda, direita) or sombra > 0.85))

    # figuras: manchas escuras grandes e cheias (fecha os espaços entre letras e vê o que sobra grande)
    k = max(3, int(min(h, w) * 0.03)) | 1
    fechada = cv2.morphologyEx((tinta * 255).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    aberta = cv2.morphologyEx(fechada, cv2.MORPH_OPEN, np.ones((k, k), np.uint8))
    figura = float((aberta > 0).mean())
    return {"papel_L": round(papel_L, 1), "papel_b": round(papel_b, 1), "cor": round(cor, 4),
            "tinta": round(frac_tinta, 4), "sentido": sentido, "dobra": dobra,
            "figura": round(figura, 4)}


def medir_livro(caminho: Path) -> dict:
    doc = fitz.open(str(caminho))
    n = doc.page_count
    paginas = []
    for i in _paginas_da_amostra(n):
        pg = doc[i]
        # pg.rect é a página como se vê (já girada pelo /Rotate); as imagens vêm nas medidas da página
        # sem girar (o cropbox), por isso a área é contada contra o cropbox (conferido no Mário: /Rotate 270)
        larg_cm, alt_cm = pg.rect.width / 72 * 2.54, pg.rect.height / 72 * 2.54
        r = pg.cropbox
        imagens = []
        for info in pg.get_image_info(xrefs=True):
            bx = fitz.Rect(info["bbox"]) & r
            if bx.is_empty:
                continue
            imagens.append({"area": (bx.width * bx.height) / max(1.0, r.width * r.height),
                            "px": (info.get("width", 0), info.get("height", 0)),
                            "bpc": info.get("bpc"), "cs": info.get("cs-name"),
                            "bbox": bx})
        imagens.sort(key=lambda d: -d["area"])
        grandes = [im for im in imagens if im["area"] >= 0.5]
        letras = len(pg.get_text("text").strip())
        dpi = None
        if imagens and imagens[0]["area"] >= COBRE:
            im = imagens[0]
            pw, ph = im["px"]
            bw, bh = im["bbox"].width / 72, im["bbox"].height / 72
            if bw > 0 and bh > 0:
                dpi = round(((pw / bw) + (ph / bh)) / 2)
        try:
            mini = _medidas_da_miniatura(_miniatura(pg))
        except Exception as erro:  # página que não desenha: anota e segue
            mini = {"erro": str(erro)}
        paginas.append({"pagina": i + 1, "larg_cm": round(larg_cm, 1), "alt_cm": round(alt_cm, 1),
                        "rotacao": pg.rotation, "scan": bool(imagens and imagens[0]["area"] >= COBRE),
                        "bitonal": bool(imagens and imagens[0].get("bpc") == 1),
                        "cs": str(imagens[0].get("cs")) if imagens else None,
                        "imagens_grandes": len(grandes), "letras": letras, "dpi": dpi, **mini})
    metadados = doc.metadata or {}
    doc.close()
    return {"paginas_pdf": n, "amostra": paginas,
            "produtor": (metadados.get("producer") or "")[:80],
            "criador": (metadados.get("creator") or "")[:80]}


def resumir(reg: dict) -> dict:
    """Junta as páginas da amostra numa ficha do livro."""
    am = [p for p in reg["amostra"] if "erro" not in p]
    if not am:
        return {"tipo_base": "não abriu"}

    def maioria(chave, valor):
        return sum(1 for p in am if p.get(chave) == valor) / len(am)

    scan = maioria("scan", True) >= 0.6
    camada_texto = sum(1 for p in am if p["letras"] >= LETRAS_TEXTO) / len(am) >= 0.5
    camadas = sum(1 for p in am if p["imagens_grandes"] >= 2) / len(am) >= 0.5
    bitonal = maioria("bitonal", True) >= 0.6
    deitada = sum(1 for p in am if p["larg_cm"] > p["alt_cm"] * 1.05) / len(am) >= 0.5
    linhas_de_lado = maioria("sentido", "de lado") >= 0.5
    dobra = maioria("dobra", True) >= 0.5
    dpis = [p["dpi"] for p in am if p.get("dpi")]
    larg = float(np.median([p["larg_cm"] for p in am]))
    alt = float(np.median([p["alt_cm"] for p in am]))
    papel_b = float(np.median([p["papel_b"] for p in am]))
    papel_L = float(np.median([p["papel_L"] for p in am]))
    cor = float(np.median([p["cor"] for p in am]))
    figura = float(np.max([p["figura"] for p in am]))
    if not scan and camada_texto:
        base = "texto digitado"
    elif scan:
        base = "scan"
    else:
        base = "misto"
    if base == "scan":
        if deitada and linhas_de_lado:
            forma = "deitado, uma página por folha (girar)"
        elif deitada and dobra:
            forma = "duas páginas por folha (dividir)"
        elif deitada:
            forma = "folha deitada (a conferir: duas páginas?)"
        else:
            forma = "uma página por folha, de pé"
    else:
        forma = "de pé" if not deitada else "deitada"
    return {"tipo_base": base, "forma": forma, "camada_texto": camada_texto, "camadas_fundo": camadas,
            "bitonal": bitonal,
            "dpi": int(np.median(dpis)) if dpis else None, "larg_cm": round(larg, 1),
            "alt_cm": round(alt, 1), "papel_L": round(papel_L, 1), "papel_b": round(papel_b, 1),
            "cor": round(cor, 4), "figura_max": round(figura, 4),
            "papel": ("amarelado" if papel_b > 12 else "levemente amarelado" if papel_b > 6 else "branco/cinza"),
            "colorido": cor > 0.02, "tem_figura": figura > 0.03}


def main() -> int:
    linhas = list(csv.DictReader(PLANILHA.open(encoding="utf-8-sig")))
    antigo = {}
    if SAIDA.exists():
        antigo = {r["ID"]: r for r in json.loads(SAIDA.read_text(encoding="utf-8"))}
    saida = []
    t0 = time.time()
    for k, linha in enumerate(linhas, 1):
        caminho = Path(linha["Caminho de entrada"])
        reg = {"ID": linha["ID"], "autor": linha["Autor"], "titulo": linha["Título"],
               "ano": linha["Ano"], "paginas_planilha": linha["Páginas"], "mb": linha["Tamanho MB"],
               "arquivo": linha["Arquivo"], "caminho": str(caminho),
               "titulo_normal": _normalizar(linha["Título"])}
        if linha["ID"] in antigo and "ficha" in antigo[linha["ID"]]:
            saida.append(antigo[linha["ID"]])
            continue
        try:
            reg.update(medir_livro(caminho))
            reg["ficha"] = resumir(reg)
        except Exception as erro:
            reg["erro"] = f"{type(erro).__name__}: {erro}"
        saida.append(reg)
        print(f"{k:3}/{len(linhas)} {linha['ID']} {reg.get('ficha', {}).get('tipo_base', reg.get('erro'))} "
              f"{reg.get('ficha', {}).get('forma', '')} ({time.time() - t0:.0f} s)", flush=True)
        if k % 10 == 0:
            SAIDA.parent.mkdir(parents=True, exist_ok=True)
            SAIDA.write_text(json.dumps(saida, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(saida, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print("gravado", SAIDA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
