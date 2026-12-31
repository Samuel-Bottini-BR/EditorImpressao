"""Grava um livro editado em D:\\Livros para imprimir\\ e acrescenta as linhas do registro_edicao.csv (D-1110, D-1112).

Uso (da pasta da cópia de trabalho):
    python relatorios/conserto-dos-livros-2026-12-26/programas/gravar_no_destino.py <pdf_editado> "<Autor>\\<Obra>[\\Volume NN]\\<nome>.pdf" \
        "<avisos>" [--escolha="..."] [--corte="..."] ID [ID ...]

Terceira rodada (23/12): o registro já existe com 8 colunas (a segunda rodada o criou); para não desalinhar as linhas
antigas, o jeito de cortar vai no começo da coluna "Avisos" ("Jeito de cortar: ..."), e não numa coluna nova. E as
quatro colunas da planilha (D-1127) vão para `colunas_da_planilha.csv`, ao lado (uma linha por cópia de origem: o ID da
linha, "Situação", "Editado em", "Caminho de saída", "Observação do editor"), também só acrescentando.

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
COLUNAS = DESTINO / "colunas_da_planilha.csv"
CABECALHO_COLUNAS = ["ID na planilha", "Situação", "Editado em", "Caminho de saída", "Observação do editor"]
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
    escolha, corte = "", ""
    while ids and ids[0].startswith("--"):
        chave, valor = ids[0][2:].split("=", 1)
        if chave == "escolha":
            escolha = valor
        elif chave == "corte":
            corte = valor
        ids = ids[1:]
    if not corte:
        print("PAREI: falta o --corte (o jeito de cortar usado vai no registro, ordem de 23/12)")
        return 2
    avisos = f"Jeito de cortar: {corte}. {avisos}"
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
    # as quatro colunas da planilha (D-1127), num arquivo ao lado (a planilha da Biblioteca Digital só se lê)
    novo_c = not COLUNAS.exists()
    with COLUNAS.open("a", encoding="utf-8-sig" if novo_c else "utf-8", newline="") as f:
        w = csv.writer(f)
        if novo_c:
            w.writerow(CABECALHO_COLUNAS)
        for i in ids:
            w.writerow([i, "editado", time.strftime("%d/%m/%Y"), str(alvo), avisos])
    lidas_c = list(csv.reader(COLUNAS.open(encoding="utf-8-sig")))
    ok = ok and all(any(r[0] == i and r[3] == str(alvo) for r in lidas_c) for i in ids)
    print("gravado:", alvo, n_editado, "páginas; registro:", len(linhas), "linha(s) nova(s); conferido:", ok)
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
