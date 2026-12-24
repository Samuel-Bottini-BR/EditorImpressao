"""Confere página por página dois arquivos SÓ DE IMAGEM do mesmo livro (fotos de exemplares diferentes) (D-1116).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/alinhar_por_desenho.py GRUPO ID_A ID_B [GRUPO ID_A ID_B ...]

Por que existe: a miniatura de `conferir_inteiros.py` não reconhece a mesma página em duas fotos diferentes (um
exemplar fotografado aberto, com a página curva e a vizinha aparecendo; outro plano, em preto e branco; ou a folha
deitada). Aqui a comparação é pelos pontos marcantes do desenho da página (ORB do OpenCV, a mesma conta de
`comparar_pares.py`), que acham a mesma página impressa mesmo girada, em outra escala ou outra cor.

Como: anda pelas páginas de A mantendo o desvio atual (B - A); para cada página de A compara com as páginas de B no
desvio atual, 3 para cada lado. A melhor vira o par quando tem nota boa (0,08 ou mais) e é bem melhor que a segunda
(1,5 vez): então o desvio passa a ser o dela. Sem par seguro, a página de A fica "sem par" (sobra ou falta) e o desvio
não muda. As páginas de B que ninguém pegou ficam "sem par" do lado de B.
Grava no mesmo `saida_edicao3b/inteiros.json` (chave "GRUPO|A|B", com "como": "desenho") e imprime o resumo.

Só lê os livros. Seguro mudar: janela, nota mínima, razão. Arriscado: dar como inteiro sem olhar as sobras.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comparar_pares import _mancha, _nota_do_desenho  # noqa: E402  (a mesma conta de "mesma página")

import fitz  # noqa: E402

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
SAIDA = RAIZ / "saida_edicao3b" / "inteiros.json"
JANELA = 3
NOTA_MIN = 0.08
RAZAO = 1.5


class Pontos:
    def __init__(self, caminho: str):
        self.doc = fitz.open(caminho)
        self.n = self.doc.page_count
        self._p = {}

    def __call__(self, i: int):
        if i not in self._p:
            self._p[i] = _mancha(self.doc, i)
        return self._p[i]


def nota(a: Pontos, i: int, b: Pontos, j: int) -> float:
    ma, mb = a(i), b(j)
    if ma is None or mb is None:
        return 0.0
    return _nota_do_desenho(ma, mb)


def alinhar(a: Pontos, b: Pontos, desvio0: int) -> dict:
    desvio = desvio0
    pares, so_a = [], []
    usados = set()
    for i in range(a.n):
        cands = [j for j in range(i + desvio - JANELA, i + desvio + JANELA + 1) if 0 <= j < b.n and j not in usados]
        notas = sorted(((nota(a, i, b, j), j) for j in cands), reverse=True)
        if notas and notas[0][0] >= NOTA_MIN and (len(notas) < 2 or notas[0][0] >= RAZAO * max(notas[1][0], 1e-6)):
            s, j = notas[0]
            pares.append((i + 1, j + 1, round(s, 3)))
            usados.add(j)
            desvio = j - i
        else:
            so_a.append(i + 1)
    so_b = [j + 1 for j in range(b.n) if j not in usados]
    return {"paginas_a": a.n, "paginas_b": b.n, "pares": pares, "so_a": so_a, "so_b": so_b, "fracos": [],
            "como": "desenho"}


def main(argv: list[str]) -> int:
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    pares_amostra = json.loads((RAIZ / "saida_edicao3b" / "pares.json").read_text(encoding="utf-8"))
    res = json.loads(SAIDA.read_text(encoding="utf-8")) if SAIDA.exists() else {}
    for g, ia, ib in zip(argv[0::3], argv[1::3], argv[2::3]):
        t0 = time.time()
        # o desvio de partida: o mais comum da amostra de 12 páginas, se houver (senão 0)
        amostra = pares_amostra.get(f"{ia}|{ib}") or {}
        inv = pares_amostra.get(f"{ib}|{ia}") or {}
        d0 = amostra.get("desvio_mais_comum")
        if d0 is None and inv.get("desvio_mais_comum") is not None:
            d0 = -inv["desvio_mais_comum"]
        r = alinhar(Pontos(regs[ia]["caminho"]), Pontos(regs[ib]["caminho"]), d0 or 0)
        r["segundos"] = round(time.time() - t0)
        res[f"{g}|{ia}|{ib}"] = r
        SAIDA.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
        print(g, ia, ib, r["paginas_a"], r["paginas_b"], "pares", len(r["pares"]), "so no 1:", r["so_a"],
              "so no 2:", r["so_b"], f"{r['segundos']}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
