"""Segunda passada da conferência "os arquivos estão inteiros?" (D-1116): separa o que sobra ou falta de verdade.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/sobras.py

Por que existe: o alinhamento (`conferir_inteiros.py` pelo texto e pela miniatura; `alinhar_por_desenho.py` pelos
pontos do desenho) deixa "sem par" algumas páginas que são a mesma nos dois arquivos, mas em que a comparação não
teve certeza: página em branco, gravura sem texto, letra gótica mal lida pelo OCR, foto escura. Essas aparecem SEMPRE
em número igual dos dois lados, entre dois pares com o mesmo desvio (ex.: A 40 ↔ B 42 e A 42 ↔ B 44: a A 41 só pode
ser a B 43, pela posição). Só quando o número de páginas entre dois pares é DIFERENTE nos dois arquivos é que um deles
tem página a mais ou a menos ali. É isso que esta passada separa:
  - "pela posição": os trechos entre dois pares com o mesmo tamanho nos dois arquivos (página que não sobra nem falta);
  - "trecho diferente": os trechos de tamanho diferente (sobra ou falta de verdade; o que sobra é mostrado);
  - o começo e o fim (antes do primeiro par e depois do último): capa, guardas, folhas da biblioteca, régua de cor.
Grava `saida_edicao3b/sobras.json` e imprime o resumo. Só lê `saida_edicao3b/inteiros.json`; não abre os livros.

Seguro mudar: nada de conta aqui. Arriscado: tomar "pela posição" como prova de que a página é a mesma; uma troca de
página (outra página no mesmo lugar) passaria; a amostra a olho de uma página a cada 20 é a conferência disso.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
ENTRADA = RAIZ / "saida_edicao3b" / "inteiros.json"
SAIDA = RAIZ / "saida_edicao3b" / "sobras.json"


def separar(r: dict) -> dict:
    pares = sorted((p[0], p[1]) for p in r["pares"])
    if not pares:
        return {"comeco_a": list(range(1, r["paginas_a"] + 1)), "comeco_b": list(range(1, r["paginas_b"] + 1)),
                "fim_a": [], "fim_b": [], "trechos": [], "pela_posicao": 0}
    trechos, pela_posicao = [], 0
    for (i1, j1), (i2, j2) in zip(pares, pares[1:]):
        da, db = i2 - i1 - 1, j2 - j1 - 1
        if da == db:
            pela_posicao += da
        else:
            trechos.append({"a": list(range(i1 + 1, i2)), "b": list(range(j1 + 1, j2)),
                            "entre_a": [i1, i2], "entre_b": [j1, j2]})
    (ia0, jb0), (ia1, jb1) = pares[0], pares[-1]
    return {"comeco_a": list(range(1, ia0)), "comeco_b": list(range(1, jb0)),
            "fim_a": list(range(ia1 + 1, r["paginas_a"] + 1)), "fim_b": list(range(jb1 + 1, r["paginas_b"] + 1)),
            "trechos": trechos, "pela_posicao": pela_posicao, "pares": len(pares),
            "paginas_a": r["paginas_a"], "paginas_b": r["paginas_b"]}


def main() -> int:
    dados = json.loads(ENTRADA.read_text(encoding="utf-8"))
    res = {}
    for chave in sorted(dados):
        r = dados[chave]
        if "pares" not in r:
            continue
        s = separar(r)
        res[chave] = s
        print(chave, f"{r['paginas_a']}x{r['paginas_b']}", "pares", s.get("pares"), "pela posição", s["pela_posicao"],
              "| começo A", s["comeco_a"], "B", s["comeco_b"], "| fim A", s["fim_a"], "B", s["fim_b"],
              "| trechos diferentes:", [(t["a"], t["b"]) for t in s["trechos"]], flush=True)
    SAIDA.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
