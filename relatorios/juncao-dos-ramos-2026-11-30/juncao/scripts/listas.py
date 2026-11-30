r"""Tira do inventário aprovado (inventario.md) as listas da junção, por programa (nunca à mão).

Gera, em juncao/scripts/listas/ (arquivos com separador NUL, porque há nomes com acento e espaço):
- trazer_igual.nul   : os caminhos da tabela 1 classificados "trazer igual" (devem ser 1200)
- juntar_a_mao.nul   : os "juntar à mão" (3)
- nao_trazer.nul     : os "não trazer" (8 linhas da tabela 1)
- triagem.nul        : os caminhos da tabela 3 (10)
e confere com o git: cada "trazer igual" existe no `fase-1` (0c2ad709) e cada um da triagem existe no ramo da triagem
(3fbea37c). Para na hora se a conta não bater (nada é trazido com lista errada).

Seguro mudar: nada da lógica de ler a tabela sem mudar também a prova (conferir_juncao.py usa as mesmas listas).
Uso: python listas.py   (rodar de dentro da cópia juncao)
"""
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.dirname(os.path.dirname(AQUI))          # relatorios/juncao-dos-ramos-2026-11-30
INVENTARIO = os.path.join(PASTA, "inventario.md")
SAIDA = os.path.join(AQUI, "listas")
FASE1 = "0c2ad7098d1de2f510f65fcc7024eba828e2417f"
TRIAGEM = "3fbea37c60cf0107be7b5bf803cad245fc890af4"
LINHA = re.compile(r"^\| `([^`]+)` \| ([^|]+) \| ([^|]+) \| ([^|]+) \| (.*) \|$")
LINHA_T3 = re.compile(r"^\| `([^`]+)` \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$")


def ler_tabelas():
    """Devolve (tabela1, tabela3): listas de (caminho, classificação)."""
    t1, t3, secao = [], [], None
    with open(INVENTARIO, encoding="utf-8") as f:
        for linha in f:
            linha = linha.rstrip("\n")
            if linha.startswith("## "):
                secao = linha
                continue
            if secao and secao.startswith("## Tabela 1"):
                m = LINHA.match(linha)
                if m:
                    t1.append((m.group(1), m.group(4).strip()))
            elif secao and secao.startswith("## Tabela 3"):
                m = LINHA_T3.match(linha)
                if m:
                    t3.append((m.group(1), m.group(4).strip()))
    return t1, t3


def arvore(commit):
    """Todos os caminhos de arquivo de um commit (git ls-tree -r -z), como conjunto."""
    saida = subprocess.run(["git", "ls-tree", "-r", "-z", "--name-only", commit], capture_output=True, check=True).stdout
    return {p.decode("utf-8") for p in saida.split(b"\0") if p}


def gravar(nome, caminhos):
    os.makedirs(SAIDA, exist_ok=True)
    with open(os.path.join(SAIDA, nome), "wb") as f:
        f.write(b"".join(c.encode("utf-8") + b"\0" for c in caminhos))


def main():
    t1, t3 = ler_tabelas()
    por = {}
    for c, cl in t1:
        por.setdefault(cl, []).append(c)
    contas = {k: len(v) for k, v in por.items()}
    print("tabela 1:", len(t1), contas, "| tabela 3:", len(t3))
    erros = []
    if len(t1) != 1212 or len(set(c for c, _ in t1)) != 1212:
        erros.append("tabela 1 não tem 1212 caminhos únicos")
    if contas.get("trazer igual") != 1200 or contas.get("juntar à mão") != 3 or contas.get("não trazer") != 8:
        erros.append(f"classificação diferente da aprovada: {contas}")
    if len(t3) != 10 or any(cl != "trazer igual" for _, cl in t3):
        erros.append("tabela 3 não tem 10 'trazer igual'")
    f1 = arvore(FASE1)
    tr = arvore(TRIAGEM)
    faltam = [c for c in por.get("trazer igual", []) if c not in f1]
    faltam3 = [c for c, _ in t3 if c not in tr]
    if faltam or faltam3:
        erros.append(f"não existem no ramo de origem: fase-1 {faltam[:5]} ({len(faltam)}); triagem {faltam3}")
    if erros:
        print("PARADO:", erros)
        return 1
    gravar("trazer_igual.nul", sorted(por["trazer igual"]))
    gravar("juntar_a_mao.nul", sorted(por["juntar à mão"]))
    gravar("nao_trazer.nul", sorted(por["não trazer"]))
    gravar("duvida.nul", sorted(por.get("dúvida para o Samuel", [])))
    gravar("triagem.nul", sorted(c for c, _ in t3))
    print("listas gravadas em", SAIDA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
