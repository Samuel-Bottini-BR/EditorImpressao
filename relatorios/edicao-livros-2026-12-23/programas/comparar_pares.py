"""Confere, página a página numa amostra, se dois PDFs diferentes da planilha são o MESMO livro escaneado duas vezes.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/comparar_pares.py [ID_A ID_B ...]

Por que existe (D-1112): o Samuel quer escolher, entre dois scans do mesmo livro, qual editar; o outro fica no acervo.
Antes de perguntar, é preciso conferir que são mesmo o mesmo livro (as mesmas páginas, na mesma ordem), e não duas
edições diferentes da mesma obra.

Como confere, só lendo (fitz.open; nunca grava nos livros):
  - escolhe 12 páginas espalhadas no livro A (de 8% a 92% do livro);
  - para cada uma, procura no livro B a página mais parecida numa janela em volta da mesma posição relativa;
  - "parecida" = texto da camada de OCR quase igual (quando os dois têm texto naquela página), senão os pontos
    marcantes do desenho da página casando com a mesma geometria (ORB + RANSAC, do OpenCV);
  - anota a nota de cada par de páginas (0 a 1) e a diferença de número de página entre A e B (o "desvio").
Se quase todas as páginas acham par com nota alta e o desvio é quase constante, é o mesmo livro (o desvio é a
diferença de capa, guardas e folhas da biblioteca no começo). Grava `saida_edicao3b/pares.json`.

Seguro mudar: quantas páginas, o tamanho da janela, a resolução da miniatura. Arriscado: tomar uma nota média como
prova sem olhar as imagens; a prova de verdade é a imagem lado a lado (`imagem_dos_pares.py`), aberta a olho.
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

import cv2
import fitz
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
SAIDA = RAIZ / "saida_edicao3b" / "pares.json"

AMOSTRAS = 12
JANELA = 14        # páginas para cada lado da posição esperada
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


def _pedacos(t: str) -> set[str]:
    """Os pedaços de 4 letras seguidas do texto (para comparar dois textos lidos por OCR)."""
    return {t[i: i + 4] for i in range(len(t) - 3)}


def _mancha(doc: fitz.Document, i: int):
    """Os pontos marcantes do desenho da página (ORB do OpenCV), para comparar páginas sem camada de texto.

    A página é desenhada em cinza com 800 pontos de largura e o contraste é igualado aos pedaços (CLAHE), para que a
    cor do papel e a sombra da foto não mandem. Dois scans da mesma página impressa têm centenas de pontos que casam
    com a mesma geometria (a mesma página, só deslocada, girada ou em outra escala); páginas diferentes, quase nenhum.
    """
    try:
        p = doc[i]
        z = 800 / max(p.rect.width, p.rect.height)
        pix = p.get_pixmap(matrix=fitz.Matrix(z, z), colorspace=fitz.csGRAY)
    except Exception:
        return None
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w)
    a = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(a)
    kp, des = _ORB.detectAndCompute(a, None)
    if des is None or len(kp) < 20:
        return None
    return np.float32([k.pt for k in kp]), des


_ORB = cv2.ORB_create(nfeatures=1500)
_CASADOR = cv2.BFMatcher(cv2.NORM_HAMMING)


def _nota_do_desenho(ma, mb) -> float:
    """Quantos pontos casam com a mesma geometria (RANSAC), dividido por 150 (limitado a 1)."""
    (pa, da), (pb, db) = ma, mb
    bons = []
    for m in _CASADOR.knnMatch(da, db, k=2):
        if len(m) == 2 and m[0].distance < 0.75 * m[1].distance:
            bons.append(m[0])
    if len(bons) < 8:
        return 0.0
    src = pa[[m.queryIdx for m in bons]]
    dst = pb[[m.trainIdx for m in bons]]
    _, ok = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=6.0)
    return 0.0 if ok is None else min(1.0, float(ok.sum()) / 150)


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
        # Pedaços de 4 letras em comum (Jaccard): rápido e tolera os erros de OCR, diferentes nos dois scans.
        ga, gb = _pedacos(ta), _pedacos(tb)
        return len(ga & gb) / max(1, len(ga | gb)), "texto"
    ma, mb = a.mancha(ia), b.mancha(ib)
    if ma is None or mb is None:
        return 0.0, "vazia"
    return _nota_do_desenho(ma, mb), "mancha"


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
    # Calibrado em 22/12 no LUL-067 x LUL-087 (mesmo livro: 0,85 a 0,92) e LUL-067 x LUL-069 (outro volume: 0,07 a
    # 0,16) pelo texto; pela mancha a separação é fraca (0,49 a 0,79 em livros diferentes do Mário): a mancha sozinha
    # nunca decide, só a imagem lado a lado, aberta a olho.
    altos = [p for p in pares if p["nota"] >= (0.50 if p["como"] == "texto" else 0.30)]
    # O sinal mais forte entre dois exemplares diferentes da mesma edição (fotos de livros de bibliotecas
    # diferentes, em que os pontos casam pouco): o desvio fica igual em quase todas as amostras. Em livros
    # diferentes ele pula ao acaso (calibrado em 22/12: LUL-112 x LUL-113, +8 nas 12; MFS-029 x MFS-024, ao acaso).
    moda = max(set(desvios), key=desvios.count) if desvios else None
    constantes = sum(1 for d in desvios if moda is not None and abs(d - moda) <= 2)
    return {"a": id_a, "b": id_b, "paginas_a": a.n, "paginas_b": b.n, "pares": pares,
            "desvios": desvios, "altos": len(altos), "amostras": len(pares),
            "desvio_mais_comum": moda, "desvios_constantes": constantes}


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
              "constantes", r.get("desvios_constantes"),
              "desvios", r.get("desvios"), r.get("erro", ""), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
