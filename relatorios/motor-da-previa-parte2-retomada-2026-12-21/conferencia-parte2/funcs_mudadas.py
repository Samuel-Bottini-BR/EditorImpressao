"""Conferencia da segunda parte da previa (verificador, 22/12/2026), item 1.

Lista, arquivo por arquivo de tests/, os nomes de nivel de modulo (funcoes, classes,
atribuicoes, imports) que mudaram, entraram ou sairam entre dois commits. Le o git
so para mostrar arquivos (git show); nao muda nada.

Uso: python funcs_mudadas.py <commit_antes> <commit_depois> <pasta_do_repositorio>
"""
import ast
import subprocess
import sys

A, B, REPO = sys.argv[1], sys.argv[2], sys.argv[3]


def mostrar(commit, caminho):
    r = subprocess.run(["git", "-C", REPO, "show", f"{commit}:{caminho}"], capture_output=True)
    return None if r.returncode else r.stdout.decode("utf-8")


def blocos(fonte):
    saida = {}
    if fonte is None:
        return saida
    arvore = ast.parse(fonte)
    linhas = fonte.splitlines()
    for n in arvore.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            nome = n.name
        elif isinstance(n, ast.Assign):
            nome = ",".join(ast.unparse(x) for x in n.targets)
        elif isinstance(n, ast.AnnAssign):
            nome = ast.unparse(n.target)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            nome = "import:" + ast.unparse(n)
        else:
            continue
        ini = min([d.lineno for d in getattr(n, "decorator_list", [])] + [n.lineno])
        saida[nome] = "\n".join(linhas[ini - 1:n.end_lineno])
    return saida


arquivos = subprocess.run(["git", "-C", REPO, "diff", "--name-only", A, B, "--", "tests/"],
                          capture_output=True, text=True).stdout.split()
for caminho in arquivos:
    a, b = blocos(mostrar(A, caminho)), blocos(mostrar(B, caminho))
    print("===", caminho)
    for k in sorted(set(a) | set(b)):
        if k not in a:
            print("  NOVO   ", k)
        elif k not in b:
            print("  SAIU   ", k)
        elif a[k] != b[k]:
            print("  MUDOU  ", k)
