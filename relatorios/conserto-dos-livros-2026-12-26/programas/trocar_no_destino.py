"""Troca um livro já gravado em D:\\Livros para imprimir\\ pelo acertado à mão e atualiza a linha dele nos dois registros.

Uso: python trocar_no_destino.py <caso.json> [--so-ver]
O caso.json: {"novo": PDF acertado, "alvo": caminho do PDF em D:\\Livros para imprimir, "ids": [...],
              "trocar": [[texto errado, texto certo], ...], "acrescentar": "o que foi acertado e o que ficou"}

Em ordem, e o que faz se algo falhar:
  1. O PDF novo abre? O alvo existe? Os IDs têm linha com esse alvo no registro? Os textos a trocar estão lá? Se não, PARA
     sem gravar nada.
  2. Copia o PDF de hoje para pdfs\\antes-do-conserto\\ (mesmo nome) e confere o SHA-1. Se já houver uma cópia lá, ela só
     serve se for igual ao de hoje, ou se o de hoje já for um acerto meu (a primeira cópia nunca é trocada).
  3. Copia o novo para o lado do alvo (.novo), confere o SHA-1 e só então troca de uma vez (os.replace: ou fica o de antes,
     ou o novo, nunca metade).
  4. Nos dois CSV (outro agente também escreve neles, D-1194): lê LOGO ANTES, muda só as linhas destes IDs com este alvo,
     grava num arquivo ao lado, confere que ninguém mexeu nesse meio-tempo, troca, relê e confere que as outras linhas são
     exatamente as de antes. Se o arquivo mudou no meio, tenta de novo. O colunas_da_planilha.csv não tem linha dos livros da
     primeira rodada: nesse caso só diz, não cria.
Arriscado: mudar a ordem dos passos 2 e 3 (a cópia do PDF de hoje é a única volta).
"""
import csv
import hashlib
import io
import json
import os
import shutil
import sys
import time
from pathlib import Path

import fitz

from lugares import PDFS

BASE = Path(r"D:\Livros para imprimir")
GUARDA = PDFS / "antes-do-conserto"
# (arquivo, coluna do caminho do PDF, coluna do texto, coluna do número de páginas ou None)
CSVS = [(BASE / "registro_edicao.csv", 2, 5, 4), (BASE / "colunas_da_planilha.csv", 3, 4, None)]


def sha(p):
    h = hashlib.sha1()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def paginas(p):
    with fitz.open(p) as d:
        return len(d)


def ler(bruto):
    return list(csv.reader(io.StringIO(bruto.decode("utf-8-sig"), newline="")))


def escrever(linhas):
    s = io.StringIO(newline="")
    csv.writer(s).writerows(linhas)
    return b"\xef\xbb\xbf" + s.getvalue().encode("utf-8")


def novas_linhas(bruto, caso, c_pdf, c_txt, c_pag, n_pag):
    """(linhas todas, índices mudados). Só mexe nas linhas dos IDs do caso que apontam para o alvo do caso."""
    linhas = ler(bruto)
    assert escrever(linhas) == bruto, "o CSV não volta igual depois de lido e escrito; PAREI"
    mexidas = []
    for i, l in enumerate(linhas[1:], 1):
        if l[0] in caso["ids"] and Path(l[c_pdf]) == Path(caso["alvo"]):
            t = l[c_txt]
            for errado, certo in caso.get("trocar", []):
                assert errado in t, f"não achei na linha {l[0]}: {errado!r}"
                t = t.replace(errado, certo)
            l[c_txt] = t.rstrip() + " " + caso["acrescentar"]
            if c_pag is not None:
                l[c_pag] = str(n_pag)
            mexidas.append(i)
    return linhas, mexidas


caso = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
so_ver = "--so-ver" in sys.argv
novo, alvo = Path(caso["novo"]), Path(caso["alvo"])
assert novo.exists() and alvo.exists(), "falta o PDF novo ou o alvo"
assert BASE in alvo.parents, "o alvo não está em D:\\Livros para imprimir"
n_pag = paginas(novo)
for arq, *cols in CSVS:
    linhas, mexidas = novas_linhas(arq.read_bytes(), caso, *cols, n_pag)
    print(arq.name, "linhas a mudar:", [linhas[i][0] for i in mexidas] or "nenhuma (o livro não tem linha neste arquivo)")
    if arq.name.startswith("registro") and sorted(linhas[i][0] for i in mexidas) != sorted(caso["ids"]):
        raise SystemExit("PAREI: o registro não tem as linhas esperadas")
print("páginas: hoje", paginas(alvo), "novo", n_pag)
if so_ver:
    raise SystemExit("só vi; nada gravado")

GUARDA.mkdir(exist_ok=True)
copia = GUARDA / alvo.name
if not copia.exists():
    shutil.copy2(alvo, copia)
    assert sha(copia) == sha(alvo), "a cópia de antes não ficou igual; PAREI"
    print("guardado o de hoje:", copia, sha(copia)[:12])
else:
    print("a cópia de antes já existia e não foi trocada:", copia, "igual ao de hoje:", sha(copia) == sha(alvo))
    if sha(copia) != sha(alvo) and not caso.get("de_novo"):
        raise SystemExit("PAREI: a cópia guardada não é o PDF de hoje (ponha de_novo no caso se o de hoje já é um acerto meu)")
lado = alvo.with_suffix(".novo")
shutil.copy2(novo, lado)
assert sha(lado) == sha(novo), "a cópia do novo não ficou igual; PAREI"
os.replace(lado, alvo)
assert sha(alvo) == sha(novo) and paginas(alvo) == n_pag
print("trocado:", alvo, n_pag, "páginas")
for arq, *cols in CSVS:
    for tentativa in range(5):
        antes = arq.read_bytes()
        linhas, mexidas = novas_linhas(antes, caso, *cols, n_pag)
        if not mexidas:
            print(arq.name, "sem linha deste livro; não criei")
            break
        tmp = arq.with_suffix(".conserto-tmp")
        tmp.write_bytes(escrever(linhas))
        if arq.read_bytes() != antes:
            time.sleep(1)
            continue
        os.replace(tmp, arq)
        la, ld = ler(antes), ler(arq.read_bytes())
        outras = all(a == d for i, (a, d) in enumerate(zip(la, ld)) if i not in mexidas) and len(la) == len(ld)
        print(arq.name, "mudadas", len(mexidas), "de", len(ld) - 1, "linhas; as outras iguais:", outras)
        break
    else:
        raise SystemExit(f"PAREI: {arq.name} mudou enquanto eu gravava, cinco vezes; o PDF já foi trocado, falta a linha")
