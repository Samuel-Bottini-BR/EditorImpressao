"""Copia um livro da planilha para `saida_edicao3b/livros/<ID>.pdf` (uma vez só; o disco D: é lento) e confere que todas
as cópias de origem do grupo são o mesmo arquivo.

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/copiar_livro.py ID [ID ...]
O primeiro ID é o livro que se edita; os outros, as outras linhas da planilha que dizem ser o mesmo arquivo.
Continuação 2 (24/12): `--nome=<nome curto>` antes dos IDs grava a cópia como `<nome curto>.pdf` (a ordem: os códigos
da planilha são só números de linha, nunca nome de arquivo, D-1127); sem ele, fica `<ID>.pdf`, como antes.

O que faz, e o que faz se algo falhar:
  1. Lê o caminho de cada ID na planilha do Samuel (só lida). ID que não está lá: para e diz.
  2. Se a cópia já existe e tem a mesma impressão digital (SHA-1) do original, não copia de novo.
  3. Copia o original (só lendo), confere a cópia pela impressão digital; se não bater, apaga a SUA cópia e diz.
  4. Calcula a impressão digital de cada outra cópia de origem: se alguma for diferente, diz "NÃO É O MESMO ARQUIVO"
     (aí o livro não se edita uma vez só para as duas linhas: é pergunta ao Samuel).
Nunca grava nada na pasta dos livros (D:\\Livros para editar\\).
"""

from __future__ import annotations

import csv
import hashlib
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
PLANILHA = Path(r"D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv")
LIVROS = RAIZ / "saida_edicao3b" / "livros"


def sha1(p: Path) -> str:
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(8 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def main(ids: list[str]) -> int:
    nome = None
    if ids and ids[0].startswith("--nome="):
        nome, ids = ids[0].split("=", 1)[1], ids[1:]
    planilha = {l["ID"]: l for l in csv.DictReader(PLANILHA.open(encoding="utf-8-sig"))}
    faltam = [i for i in ids if i not in planilha]
    if faltam:
        print("PAREI: IDs que não estão na planilha:", faltam)
        return 2
    origem = Path(planilha[ids[0]]["Caminho de entrada"])
    destino = LIVROS / f"{nome or ids[0]}.pdf"
    LIVROS.mkdir(parents=True, exist_ok=True)
    h_origem = sha1(origem)
    if not (destino.exists() and sha1(destino) == h_origem):
        shutil.copyfile(origem, destino)
        if sha1(destino) != h_origem:
            destino.unlink()
            print("A CÓPIA NÃO CONFERE; apaguei a minha cópia:", destino)
            return 3
    print(f"{ids[0]}: copiado e conferido ({h_origem[:12]}) -> {destino}")
    ok = True
    for i in ids[1:]:
        h = sha1(Path(planilha[i]["Caminho de entrada"]))
        igual = h == h_origem
        ok &= igual
        print(f"  {i}: {'o mesmo arquivo' if igual else 'NÃO É O MESMO ARQUIVO'} ({h[:12]})")
    return 0 if ok else 4


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
