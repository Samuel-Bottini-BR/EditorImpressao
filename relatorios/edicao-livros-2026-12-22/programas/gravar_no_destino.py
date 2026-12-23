"""Grava um livro editado em D:\\Livros para imprimir\\ e acrescenta as linhas do registro_edicao.csv (D-1110, D-1112).

Uso (da pasta da cópia de trabalho):
    python relatorios/edicao-livros-2026-12-22/programas/gravar_no_destino.py <pdf_editado> "<Autor>\\<Obra>[\\Volume NN]\\<nome>.pdf" \
        "<avisos>" ID [ID ...]

O que faz, nesta ordem, e o que faz se algo falhar:
  1. Confere que o PDF editado abre e conta as páginas; se não abrir, para e diz (nada é gravado).
  2. Se o destino já existe, PARA e diz (nunca substitui um arquivo: a ordem só deixa criar e acrescentar).
  3. Cria as pastas que faltam e copia o PDF; depois confere a cópia pela impressão digital (SHA-1) e pelo número de
     páginas; se não bater, diz "A CÓPIA NÃO CONFERE" e não escreve o registro.
  4. Acrescenta no fim do registro uma linha por cópia de origem (os IDs dados: o mesmo arquivo em várias linhas da
     planilha), todas apontando para o mesmo PDF gerado (D-1112). Cria o registro com o cabeçalho se ele não existir.
     Nunca reescreve linhas antigas. Depois relê o registro e confere que as linhas novas estão lá.
O caminho de origem de cada ID vem da planilha do Samuel (coluna "Caminho de entrada"), só lida.

Seguro mudar: as colunas acrescentadas no fim. Arriscado: mudar a ordem das colunas (o registro já pode ter linhas) ou
trocar "acrescentar" por "gravar de novo" (apagaria linhas).
"""

from __future__ import annotations

import csv
import hashlib
import shutil
import sys
import time
from pathlib import Path

import fitz

PLANILHA = Path(r"D:\programas\Biblioteca Digital\Listas para impressao\Entrada do Editor - Lulio e Mario Ferreira.csv")
DESTINO = Path(r"D:\Livros para imprimir")
REGISTRO = DESTINO / "registro_edicao.csv"
CABECALHO = ["ID na planilha", "Caminho do PDF de origem", "Caminho do PDF gerado", "Páginas na origem",
             "Páginas no PDF gerado", "Avisos", "Escolha entre digitalizações", "Editado em"]


def sha1(p: Path) -> str:
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(8 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def paginas(p: Path) -> int:
    with fitz.open(p) as d:
        return d.page_count


def main(argv: list[str]) -> int:
    editado, relativo, avisos, ids = Path(argv[0]), argv[1], argv[2], argv[3:]
    escolha = ""
    if ids and ids[0].startswith("--escolha="):
        escolha, ids = ids[0].split("=", 1)[1], ids[1:]
    n_editado = paginas(editado)
    alvo = DESTINO / relativo
    if alvo.exists():
        print(f"PAREI: o destino já existe e não substituo: {alvo}")
        return 2
    planilha = {l["ID"]: l for l in csv.DictReader(PLANILHA.open(encoding="utf-8-sig"))}
    faltam = [i for i in ids if i not in planilha]
    if faltam:
        print("PAREI: IDs que não estão na planilha:", faltam)
        return 2
    alvo.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(editado, alvo)
    if sha1(alvo) != sha1(editado) or paginas(alvo) != n_editado:
        print("A CÓPIA NÃO CONFERE; o registro não foi escrito:", alvo)
        return 3
    novo = not REGISTRO.exists()
    linhas = []
    for i in ids:
        origem = Path(planilha[i]["Caminho de entrada"])
        linhas.append([i, str(origem), str(alvo), paginas(origem), n_editado, avisos, escolha,
                       time.strftime("%d/%m/%Y %H:%M")])
    with REGISTRO.open("a", encoding="utf-8-sig" if novo else "utf-8", newline="") as f:
        w = csv.writer(f)
        if novo:
            w.writerow(CABECALHO)
        w.writerows(linhas)
    lidas = list(csv.reader(REGISTRO.open(encoding="utf-8-sig")))
    ok = all(any(r[:3] == [str(x) for x in l[:3]] for r in lidas) for l in linhas)
    print("gravado:", alvo, n_editado, "páginas; registro:", len(linhas), "linha(s) nova(s); conferido:", ok)
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
