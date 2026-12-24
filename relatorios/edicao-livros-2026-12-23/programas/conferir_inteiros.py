"""Confere se os arquivos de um mesmo livro estão inteiros, comparando TODAS as páginas de um com as do outro (D-1116).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/conferir_inteiros.py [GRUPO ...]

Por que existe: o Samuel, antes de escolher qual arquivo editar em cada livro que está na lista em mais de um arquivo,
perguntou "mas todos esses estão inteiros né?" (22/12, D-1116). O jeito combinado com ele: comparar página por página
por programa; texto quando o PDF tem o texto por dentro; miniatura pequena em tons de cinza quando é só imagem; e abrir
a olho as páginas que sobram ou faltam (e uma a cada 20, nos arquivos só de imagem).

Como, só lendo os livros (fitz.open; nunca grava neles):
  1. Para cada página de cada arquivo, uma "assinatura": as letras da camada de texto (se tiver 120 letras ou mais) e,
     quando preciso, a miniatura (64 pontos de largura, em cinza, recortada no conteúdo e posta em 32 x 48).
  2. Alinha as duas sequências de páginas como se alinha duas frases letra por letra (programação dinâmica, a conta
     clássica de Needleman e Wunsch): cada par de páginas ganha pontos se é parecido e perde se não é; pular uma página
     de um arquivo custa pouco. O resultado diz, para cada página, qual é o par dela no outro arquivo, ou que não tem par.
  3. Parecido: pelo texto, pedaços de 4 letras em comum (Jaccard; o mesmo livro deu 0,85 a 0,97, outro 0,07 a 0,16, em
     `comparar_pares.py`); pela miniatura, a correlação. Duas páginas quase em branco contam como parecidas só um pouco
     (podem ser quaisquer duas páginas em branco): quem decide o lugar delas são as vizinhas.
Grava `saida_edicao3b/inteiros.json` e imprime, por par de arquivos: as páginas sem par em cada um, os pares fracos e o
tempo. Se um par levar mais de 10 minutos, para e avisa (pedido da gerente).

Seguro mudar: os pesos do alinhamento e a largura da faixa. Arriscado: dar como "inteiro" sem abrir as páginas sem par;
o resultado só aponta, a conferência é a olho, nas imagens de `imagem_das_sobras.py`.
"""

from __future__ import annotations

import json
import re
import sys
import time
import unicodedata
from pathlib import Path

import cv2
import fitz
import numpy as np

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
SAIDA = RAIZ / "saida_edicao3b" / "inteiros.json"

LETRAS = 120          # página com menos letras que isto é comparada pela miniatura
FAIXA = 70            # páginas para cada lado da diagonal que o alinhamento examina
PULO = -0.15          # custo de deixar uma página sem par
LIMITE_S = 600        # 10 minutos por par: passou, para e avisa

# Os 23 livros e os seus arquivos (o primeiro de cada grupo é a referência). Os de texto digitado contra o livro
# impresso (grupos 21 e 23) não se alinham página a página (a paginação é outra): ficam de fora daqui e são
# conferidos pelo índice e pelo fim do texto.
GRUPOS = {
    "01": ["LUL-039", "LUL-080"], "02": ["LUL-061", "LUL-085"], "03": ["LUL-067", "LUL-087"],
    "04": ["LUL-069", "LUL-088"], "05": ["LUL-071", "LUL-092"], "06": ["LUL-073", "LUL-093"],
    "07": ["LUL-075", "LUL-095"], "08": ["LUL-076", "LUL-096"], "09": ["LUL-040", "LUL-042"],
    "10": ["LUL-043", "LUL-083"], "11": ["LUL-006", "LUL-005", "LUL-003", "LUL-002"],
    "12": ["LUL-022", "LUL-023"], "13": ["LUL-113", "LUL-112"], "14": ["LUL-108", "LUL-107"],
    "15": ["LUL-116", "LUL-117"], "16": ["LUL-033", "LUL-032", "LUL-034"], "17": ["LUL-009", "LUL-010"],
    "18": ["LUL-027", "LUL-028"], "19": ["MFS-012", "MFS-013"], "20": ["MFS-083", "MFS-087"],
    "21": ["MFS-064", "MFS-066"], "22": ["MFS-085", "MFS-086"],
}


def _letras(t: str) -> str:
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower().replace("f", "s")
    return re.sub(r"[^a-z]+", "", t)


class Arquivo:
    """As assinaturas de todas as páginas de um PDF; a miniatura só é feita quando alguém precisa dela."""

    def __init__(self, caminho: str):
        self.doc = fitz.open(caminho)
        self.n = self.doc.page_count
        self.texto = []
        for p in self.doc:
            try:
                t = _letras(p.get_text("text"))
            except Exception:
                t = ""
            self.texto.append(t)
        self.pedacos = [{t[i: i + 4] for i in range(len(t) - 3)} if len(t) >= LETRAS else None for t in self.texto]
        self._mini: dict[int, tuple[np.ndarray | None, bool]] = {}

    def mini(self, i: int) -> tuple[np.ndarray | None, bool]:
        """(miniatura normalizada ou None, a página está quase em branco)."""
        if i not in self._mini:
            try:
                p = self.doc[i]
                z = 64 / max(1.0, p.rect.width)
                pix = p.get_pixmap(matrix=fitz.Matrix(z * 2, z * 2), colorspace=fitz.csGRAY)
                a = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w).astype(np.float32)
                a = cv2.resize(a, (64, max(8, int(64 * pix.h / pix.w))), interpolation=cv2.INTER_AREA)
                h, w = a.shape
                a = a[int(h * .04): int(h * .96), int(w * .04): int(w * .96)]
                fundo = np.percentile(a, 90)
                tinta = np.clip(fundo - a, 0, None)
                if (tinta > 40).mean() < 0.004:
                    self._mini[i] = (None, True)
                else:
                    ys, xs = np.nonzero(tinta > 40)
                    c = tinta[ys.min(): ys.max() + 1, xs.min(): xs.max() + 1]
                    m = cv2.resize(c, (32, 48), interpolation=cv2.INTER_AREA)
                    m -= m.mean()
                    nn = np.linalg.norm(m)
                    self._mini[i] = ((m / nn) if nn else None, False)
            except Exception:
                self._mini[i] = (None, True)
        return self._mini[i]


def parecido(a: Arquivo, i: int, b: Arquivo, j: int) -> float:
    """Pontos do par (i de A, j de B): positivo se parecem a mesma página, negativo se não."""
    pa, pb = a.pedacos[i], b.pedacos[j]
    if pa is not None and pb is not None:
        s = len(pa & pb) / max(1, len(pa | pb))
        return s - 0.45
    if (pa is None) != (pb is None):
        # Uma tem texto e a outra não: não é a mesma página (no mesmo livro, a mesma página tem ou não tem texto
        # nos dois scans). Sem isto o programa desenharia a miniatura de páginas com texto à toa (1 s cada).
        return -0.6
    ma, ba = a.mini(i)
    mb, bb = b.mini(j)
    if ba and bb:
        return 0.05          # duas em branco: um pouco parecidas; as vizinhas decidem
    if ba or bb or ma is None or mb is None:
        return -0.6
    return float((ma * mb).sum()) - 0.75


def alinhar(a: Arquivo, b: Arquivo, inicio: float) -> dict:
    n, m = a.n, b.n
    NEG = -1e9
    # faixa em volta da diagonal proporcional
    def faixa(i):
        c = round(i * m / max(1, n))
        return max(0, c - FAIXA), min(m, c + FAIXA)
    S = {}
    T = {}
    S[(0, 0)] = 0.0
    for i in range(0, n + 1):
        lo, hi = faixa(i)
        for j in range(lo, hi + 1):
            if i == 0 and j == 0:
                continue
            best, arg = NEG, None
            if i > 0 and j > 0 and (i - 1, j - 1) in S:
                v = S[(i - 1, j - 1)] + parecido(a, i - 1, b, j - 1)
                if v > best:
                    best, arg = v, "d"
            if i > 0 and (i - 1, j) in S:
                v = S[(i - 1, j)] + PULO
                if v > best:
                    best, arg = v, "a"
            if j > 0 and (i, j - 1) in S:
                v = S[(i, j - 1)] + PULO
                if v > best:
                    best, arg = v, "b"
            if arg:
                S[(i, j)] = best
                T[(i, j)] = arg
        if time.time() - inicio > LIMITE_S:
            raise TimeoutError("passou de 10 minutos")
    # as pontas: deixar páginas sobrando no começo e no fim é permitido (são capas, guardas)
    i, j = n, m
    if (i, j) not in S:
        cands = [(S[(i, jj)], jj) for jj in range(m + 1) if (i, jj) in S]
        _, j = max(cands)
    pares, so_a, so_b = [], [], list(range(j + 1, m + 1))
    while (i, j) != (0, 0):
        arg = T.get((i, j))
        if arg == "d":
            pares.append((i, j, round(parecido(a, i - 1, b, j - 1), 3)))
            i, j = i - 1, j - 1
        elif arg == "a":
            so_a.append(i)
            i -= 1
        elif arg == "b":
            so_b.append(j)
            j -= 1
        else:  # fora da faixa: o resto do começo fica sem par
            so_a += list(range(1, i + 1))
            so_b += list(range(1, j + 1))
            break
    pares.reverse()
    fracos = [p for p in pares if p[2] < 0]
    return {"paginas_a": n, "paginas_b": m, "pares": pares, "so_a": sorted(so_a), "so_b": sorted(so_b),
            "fracos": fracos}


def main(argv: list[str]) -> int:
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    res = json.loads(SAIDA.read_text(encoding="utf-8")) if SAIDA.exists() else {}
    for g in (argv or list(GRUPOS)):
        ids = GRUPOS[g]
        ref = Arquivo(regs[ids[0]]["caminho"])
        for outro in ids[1:]:
            t0 = time.time()
            b = Arquivo(regs[outro]["caminho"])
            try:
                r = alinhar(ref, b, t0)
            except TimeoutError as e:
                r = {"erro": str(e)}
            r["segundos"] = round(time.time() - t0)
            res[f"{g}|{ids[0]}|{outro}"] = r
            SAIDA.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
            print(g, ids[0], outro, r.get("paginas_a"), r.get("paginas_b"), "pares", len(r.get("pares", [])),
                  "so no 1:", r.get("so_a"), "so no 2:", r.get("so_b"), "fracos:",
                  [(x, y) for x, y, _ in r.get("fracos", [])][:30], r.get("erro", ""), f"{r['segundos']}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
