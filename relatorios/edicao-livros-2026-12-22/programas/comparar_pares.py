"""Confere, página a página numa amostra, se dois PDFs diferentes da planilha são o MESMO livro escaneado duas vezes.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-22/programas/comparar_pares.py [ID_A ID_B ...]

Por que existe (D-1112): o Samuel quer escolher, entre dois scans do mesmo livro, qual editar; o outro fica no acervo.
Antes de perguntar, é preciso conferir que são mesmo o mesmo livro (as mesmas páginas, na mesma ordem), e não duas
edições diferentes da mesma obra.

Como confere, só lendo (fitz.open; nunca grava nos livros):
  - escolhe 12 páginas espalhadas no livro A (de 8% a 92% do livro);
  - para cada uma, procura no livro B a página mais parecida numa janela em volta da mesma posição relativa;
  - "parecida" = texto da camada de OCR quase igual (quando os dois têm texto naquela página), senão a mancha da
    página (onde está a tinta, numa miniatura recortada no conteúdo) quase igual;
  - anota a nota de cada par de páginas (0 a 1) e a diferença de número de página entre A e B (o "desvio").
Se quase todas as páginas acham par com nota alta e o desvio é quase constante, é o mesmo livro (o desvio é a
diferença de capa, guardas e folhas da biblioteca no começo). Grava `saida_teste/pares.json`.

Seguro mudar: quantas páginas, o tamanho da janela, a resolução da miniatura. Arriscado: tomar uma nota média como
prova sem olhar as imagens; a prova de verdade é a imagem lado a lado (`imagem_dos_pares.py`), aberta a olho.
"""

from __future__ import annotations

import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

import cv2
import fitz
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_teste" / "tipos.json"
SAIDA = RAIZ / "saida_teste" / "pares.json"

AMOSTRAS = 12
JANELA = 14        # páginas para cada lado da posição esperada
DPI = 24           # miniatura para a mancha da página
LETRAS_MIN = 250   # texto com menos letras que isto não serve para comparar

# Os candidatos: livros com o mesmo título (ou a mesma obra) que NÃO são o mesmo arquivo (o mesmo arquivo já foi
# conferido pela impressão digital, `impressao_digital.py`). Tirados da lista da primeira rodada e da leitura das
# folhas de rosto (`ler_folhas_de_rosto.py`). Cada par: (A, B), A = o da coluna "Obres de Ramon Lull" quando houver.
CANDIDATOS = [
    ("LUL-039", "LUL-080"), ("LUL-061", "LUL-085"), ("LUL-067", "LUL-087"), ("LUL-069", "LUL-088"),
    ("LUL-071", "LUL-092"), ("LUL-073", "LUL-093"), ("LUL-075", "LUL-095"), ("LUL-076", "LUL-096"),
    ("LUL-040", "LUL-042"), ("LUL-043", "LUL-083"),
    ("LUL-005", "LUL-006"), ("LUL-005", "LUL-002"), ("LUL-005", "LUL-003"), ("LUL-002", "LUL-003"),
    ("LUL-003", "LUL-004"),
    ("LUL-009", "LUL-010"), ("LUL-022", "LUL-023"), ("LUL-023", "LUL-025"), ("LUL-112", "LUL-113"),
    ("LUL-111", "LUL-113"), ("LUL-107", "LUL-108"), ("LUL-116", "LUL-117"), ("LUL-104", "LUL-105"),
    ("LUL-033", "LUL-034"), ("LUL-032", "LUL-033"), ("LUL-016", "LUL-033"), ("LUL-015", "LUL-016"),
    ("LUL-016", "LUL-032"), ("LUL-027", "LUL-028"), ("LUL-097", "LUL-098"), ("LUL-098", "LUL-099"),
    ("LUL-100", "LUL-103"), ("LUL-098", "LUL-103"), ("LUL-019", "LUL-031"),
    ("MFS-012", "MFS-013"), ("MFS-083", "MFS-087"), ("MFS-089", "MFS-090"), ("MFS-064", "MFS-066"),
    ("MFS-063", "MFS-064"), ("MFS-042", "MFS-043"), ("MFS-085", "MFS-086"), ("MFS-016", "MFS-068"),
]


def _so_letras(t: str) -> str:
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    t = t.replace("f", "s")  # o "s comprido" (ſ) é lido como "f" num OCR e como "s" noutro
    return re.sub(r"[^a-z]+", "", t)


def _mancha(doc: fitz.Document, i: int) -> np.ndarray | None:
    """Miniatura da tinta da página, recortada no conteúdo e posta em 48 x 64, para comparar o desenho da página."""
    try:
        pix = doc[i].get_pixmap(dpi=DPI, colorspace=fitz.csGRAY)
    except Exception:
        return None
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w)
    h, w = a.shape
    a = a[int(h * 0.03): int(h * 0.97), int(w * 0.03): int(w * 0.97)]
    _, tinta = cv2.threshold(a, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    ys, xs = np.nonzero(tinta)
    if len(xs) < 30:
        return None
    caixa = tinta[ys.min(): ys.max() + 1, xs.min(): xs.max() + 1]
    m = cv2.resize(caixa, (48, 64), interpolation=cv2.INTER_AREA).astype(np.float32)
    m = cv2.GaussianBlur(m, (3, 3), 0)
    m -= m.mean()
    n = np.linalg.norm(m)
    return m / n if n else None


class Livro:
    """Um PDF aberto só para ler, com o texto e a mancha de cada página guardados ao serem pedidos."""

    def __init__(self, caminho: str):
        self.doc = fitz.open(caminho)
        self.n = self.doc.page_count
        self._texto: dict[int, str] = {}
        self._mancha: dict[int, np.ndarray | None] = {}

    def texto(self, i: int) -> str:
        if i not in self._texto:
            try:
                self._texto[i] = _so_letras(self.doc[i].get_text("text"))
            except Exception:
                self._texto[i] = ""
        return self._texto[i]

    def mancha(self, i: int):
        if i not in self._mancha:
            self._mancha[i] = _mancha(self.doc, i)
        return self._mancha[i]


def nota(a: Livro, ia: int, b: Livro, ib: int) -> tuple[float, str]:
    """Quanto a página ia de A se parece com a ib de B (0 a 1), e se a nota veio do texto ou da mancha."""
    ta, tb = a.texto(ia), b.texto(ib)
    if len(ta) >= LETRAS_MIN and len(tb) >= LETRAS_MIN:
        return difflib.SequenceMatcher(None, ta[:1500], tb[:1500], autojunk=False).ratio(), "texto"
    ma, mb = a.mancha(ia), b.mancha(ib)
    if ma is None or mb is None:
        return 0.0, "vazia"
    return float((ma * mb).sum()), "mancha"


def comparar(id_a: str, id_b: str, caminhos: dict[str, str]) -> dict:
    a, b = Livro(caminhos[id_a]), Livro(caminhos[id_b])
    pares = []
    for k in range(AMOSTRAS):
        ia = int(a.n * (0.08 + 0.84 * k / (AMOSTRAS - 1)))
        esperado = round(ia * b.n / a.n)
        melhor = (-1.0, None, "")
        for ib in range(max(0, esperado - JANELA), min(b.n, esperado + JANELA + 1)):
            s, como = nota(a, ia, b, ib)
            if s > melhor[0]:
                melhor = (s, ib, como)
        pares.append({"pa": ia + 1, "pb": (melhor[1] + 1) if melhor[1] is not None else None,
                      "nota": round(melhor[0], 3), "como": melhor[2]})
    desvios = [p["pb"] - p["pa"] for p in pares if p["pb"] is not None]
    altos = [p for p in pares if p["nota"] >= (0.80 if p["como"] == "texto" else 0.75)]
    return {"a": id_a, "b": id_b, "paginas_a": a.n, "paginas_b": b.n, "pares": pares,
            "desvios": desvios, "altos": len(altos), "amostras": len(pares)}


def main(argv: list[str]) -> int:
    regs = json.loads(TIPOS.read_text(encoding="utf-8"))
    caminhos = {r["ID"]: r["caminho"] for r in regs}
    lista = list(zip(argv[0::2], argv[1::2])) if argv else CANDIDATOS
    resultado = json.loads(SAIDA.read_text(encoding="utf-8")) if SAIDA.exists() else {}
    for id_a, id_b in lista:
        chave = f"{id_a}|{id_b}"
        try:
            r = comparar(id_a, id_b, caminhos)
        except Exception as e:  # livro que não abre: anota, não dá como igual
            r = {"a": id_a, "b": id_b, "erro": repr(e)}
        resultado[chave] = r
        SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
        print(chave, r.get("paginas_a"), r.get("paginas_b"), "altos", r.get("altos"), "/", r.get("amostras"),
              "desvios", r.get("desvios"), r.get("erro", ""), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
