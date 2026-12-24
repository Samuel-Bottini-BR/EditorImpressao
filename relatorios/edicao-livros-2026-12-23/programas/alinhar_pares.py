"""Percorre dois arquivos do mesmo livro página por página e aponta onde um tem página que o outro não tem.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/alinhar_pares.py ID_A ID_B [ID_A ID_B ...]

Para que serve (D-1112, D-1106): antes de o Samuel escolher qual dos dois arquivos editar, dizer o que cada um tem de
diferente: página repetida, página faltando, página fora de ordem, folhas a mais no começo ou no fim.

Como: anda pelas páginas de A; para cada uma procura em B a mais parecida (a mesma conta de `comparar_pares.py`:
texto do OCR ou os pontos do desenho) perto do lugar esperado (o desvio da página anterior, 6 páginas para cada
lado). Anota cada vez que o desvio muda (B ganhou ou perdeu páginas ali) e as páginas de A sem par bom. Só lê os
livros. Grava `saida_edicao3b/alinhamento.json` e imprime um resumo.

Seguro mudar: a janela e a nota mínima. Arriscado: tomar o resumo como prova; cada mudança de desvio apontada é
conferida a olho, na imagem das páginas (`folhas_de_rosto_em_imagem.py`), antes de virar aviso.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comparar_pares import Livro, nota  # noqa: E402  (a mesma conta de "parecida")

RAIZ = Path(__file__).resolve().parents[3]
TIPOS = RAIZ / "saida_edicao3b" / "tipos.json"
SAIDA = RAIZ / "saida_edicao3b" / "alinhamento.json"
JANELA = 6
BOA = {"texto": 0.5, "mancha": 0.3}


def alinhar(a: Livro, b: Livro) -> dict:
    desvio = 0
    mudancas, sem_par = [], []
    for ia in range(a.n):
        cands = range(max(0, ia + desvio - JANELA), min(b.n, ia + desvio + JANELA + 1))
        notas = [(nota(a, ia, b, ib), ib) for ib in cands]
        if not notas:
            sem_par.append(ia + 1)
            continue
        (s, como), ib = max(notas, key=lambda x: x[0][0])
        if como == "vazia" or s < BOA.get(como, 1):
            sem_par.append(ia + 1)
            continue
        if ib - ia != desvio:
            mudancas.append({"pagina_a": ia + 1, "pagina_b": ib + 1, "desvio_antes": desvio, "desvio_depois": ib - ia})
            desvio = ib - ia
    return {"paginas_a": a.n, "paginas_b": b.n, "mudancas": mudancas, "sem_par": sem_par}


def main(argv: list[str]) -> int:
    regs = {r["ID"]: r for r in json.loads(TIPOS.read_text(encoding="utf-8"))}
    res = json.loads(SAIDA.read_text(encoding="utf-8")) if SAIDA.exists() else {}
    for ia, ib in zip(argv[0::2], argv[1::2]):
        r = alinhar(Livro(regs[ia]["caminho"]), Livro(regs[ib]["caminho"]))
        res[f"{ia}|{ib}"] = r
        SAIDA.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        sp = r["sem_par"]
        print(f"{ia}|{ib} {r['paginas_a']}x{r['paginas_b']} mudancas:",
              [(m["pagina_a"], m["pagina_b"], m["desvio_depois"]) for m in r["mudancas"]],
              f"sem par ({len(sp)}):", sp[:40], flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
