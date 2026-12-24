"""Diz o que é cada página que sobra num arquivo em relação ao outro (D-1116), antes de abrir a olho.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/classificar_sobras.py

Para cada página que `sobras.py` apontou (começo, fim e trechos de tamanho diferente), uma primeira classificação por
programa, só lendo o livro:
  - "em branco": a miniatura quase sem tinta;
  - "repetida da p. X": o texto dela é quase igual ao de outra página do MESMO arquivo (página escaneada duas vezes);
  - "texto sem par": tem texto e não é repetida (pode ser página do livro que falta no outro arquivo: olhar!);
  - "imagem": sem texto e com tinta (capa, gravura, régua de cor, folha da biblioteca: olhar).
Grava `saida_edicao3b/sobras_classificadas.json` e imprime. A palavra final é a do olho, nas imagens grandes.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conferir_inteiros import Arquivo  # noqa: E402

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
SOBRAS = RAIZ / "saida_edicao3b" / "sobras.json"
SAIDA = RAIZ / "saida_edicao3b" / "sobras_classificadas.json"


def classificar(arq: Arquivo, p: int) -> str:
    i = p - 1
    if arq.pedacos[i] is not None:
        melhor, onde = 0.0, None
        for k, outro in enumerate(arq.pedacos):
            if k == i or outro is None:
                continue
            s = len(arq.pedacos[i] & outro) / max(1, len(arq.pedacos[i] | outro))
            if s > melhor:
                melhor, onde = s, k + 1
        if melhor >= 0.5:
            return f"repetida da p. {onde}"
        return "texto sem par"
    _, branca = arq.mini(i)
    return "em branco" if branca else "imagem"


def main() -> int:
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    sobras = json.loads(SOBRAS.read_text(encoding="utf-8"))
    res = {}
    for chave, s in sobras.items():
        _, ia, ib = chave.split("|")
        arqs = {ia: Arquivo(regs[ia]["caminho"]), ib: Arquivo(regs[ib]["caminho"])}
        lado = {ia: s["comeco_a"] + s["fim_a"] + [p for t in s["trechos"] for p in t["a"]],
                ib: s["comeco_b"] + s["fim_b"] + [p for t in s["trechos"] for p in t["b"]]}
        res[chave] = {k: {p: classificar(arqs[k], p) for p in sorted(set(v))} for k, v in lado.items()}
        for k, v in res[chave].items():
            print(chave, k, {p: c for p, c in v.items()}, flush=True)
    SAIDA.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
