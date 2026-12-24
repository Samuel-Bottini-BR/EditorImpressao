"""Confere quais linhas da planilha do Samuel apontam para o MESMO arquivo, lendo o arquivo inteiro (SHA-1).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-23/programas/impressao_digital.py

Por que existe: a primeira rodada (21/12) achou os repetidos pelo tamanho e pelo primeiro e último pedaço de cada
arquivo. Isso quase sempre basta, mas "nada dá como feito o que não conferiu": aqui se lê cada PDF inteiro e se
calcula a impressão digital (SHA-1) do arquivo todo. Dois arquivos com a mesma impressão são o mesmo livro, byte a
byte; esses são os "repetidos" (D-1112: editados uma vez só, uma linha do registro por cópia de origem).

Só lê: abre cada arquivo com open(..., "rb"); nunca grava nos livros. Grava `saida_edicao3b/sha1.json`
({ID: {"caminho", "bytes", "sha1"}}), fora do git. Se um arquivo não abre (sumiu, sem permissão), anota o erro
no lugar do sha1 e segue; nunca dá o arquivo como igual a outro sem ter lido.

Seguro mudar: o tamanho do pedaço lido. Arriscado: nada; não trocar por algo que abra o arquivo para escrever.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
import time
from pathlib import Path

PLANILHA = Path(r"D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv")
RAIZ = Path(__file__).resolve().parents[3]
SAIDA = RAIZ / "saida_edicao3b" / "sha1.json"


def sha1_do_arquivo(caminho: Path) -> str:
    """Lê o arquivo inteiro, em pedaços de 8 MB, e devolve o SHA-1 em hexadecimal."""
    h = hashlib.sha1()
    with open(caminho, "rb") as f:
        while True:
            pedaco = f.read(8 * 1024 * 1024)
            if not pedaco:
                break
            h.update(pedaco)
    return h.hexdigest()


def main() -> int:
    linhas = list(csv.DictReader(PLANILHA.open(encoding="utf-8-sig")))
    resultado = json.loads(SAIDA.read_text(encoding="utf-8")) if SAIDA.exists() else {}
    t0 = time.time()
    for i, ln in enumerate(linhas, 1):
        ident = ln["ID"]
        if ident in resultado and resultado[ident].get("sha1"):
            continue
        caminho = Path(ln["Caminho de entrada"])
        try:
            reg = {"caminho": str(caminho), "bytes": caminho.stat().st_size, "sha1": sha1_do_arquivo(caminho)}
        except OSError as e:  # arquivo que sumiu ou não abre: anota, não inventa
            reg = {"caminho": str(caminho), "bytes": None, "sha1": None, "erro": repr(e)}
        resultado[ident] = reg
        SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{i}/{len(linhas)} {ident} {reg.get('sha1')} {time.time() - t0:.0f}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
