# -*- coding: utf-8 -*-
"""Confere inventario.md contra o git (as quatro contas da prova + a prova da gerente). So le.
Uso: python -I conferir.py   (sai com codigo 1 se alguma conta falhar). O resultado e impresso e vai no fim do inventario."""
import subprocess, os, re, sys
PARTIDA = "66a91d44"; F1 = "fase-1"; OB = "obra-2026-10-26"; TRBASE = "336d2a37"; TR = "3fbea37c"
AQUI = os.path.dirname(os.path.abspath(__file__)); PASTA = os.path.dirname(AQUI)
RAIZ = os.path.dirname(os.path.dirname(PASTA))
DENTRO = "relatorios/juncao-dos-ramos-2026-11-30/"


def nomes(*a):
    r = subprocess.run(["git", "diff", "--name-only", "-z"] + list(a), capture_output=True, cwd=RAIZ)
    return [x.decode("utf8") for x in r.stdout.split(b"\0") if x]


def programa(p):
    return p.split("/")[0] in ("core", "ui", "tests", "regras_dos_agentes", "ganchos") or ("/" not in p and p.endswith(".py"))


md = open(os.path.join(PASTA, "inventario.md"), encoding="utf8").read()


def tabela(titulo_ini):
    """Linhas `| `caminho` | ...` da secao que comeca com o titulo, ate o proximo '## '."""
    i = md.index(titulo_ini); j = md.find("\n## ", i + 5)
    corpo = md[i:j if j > 0 else len(md)]
    return [m.group(1) for m in re.finditer(r"^\| `([^`]+)` \|", corpo, re.M)]


t1 = tabela("## Tabela 1"); t3 = tabela("## Tabela 3")
# classificacao de cada linha da tabela 1 (quinta coluna do separador | )
classes = {}
for l in md[md.index("## Tabela 1"):md.index("## Tabela 2")].splitlines():
    m = re.match(r"^\| `([^`]+)` \| ([^|]*)\| ([^|]*)\| ([^|]*)\|", l)
    if m: classes[m.group(1)] = m.group(4).strip()
ok = True; saida = []


def conta(n, cond, txt):
    global ok
    ok = ok and cond
    saida.append("%d. %s: %s" % (n, "PASSA" if cond else "FALHA", txt))


d1 = nomes(PARTIDA, F1); d3 = nomes(TRBASE, TR)
conta(1, len(t1) == len(d1) and set(t1) == set(d1) and len(t3) == len(d3) and set(t3) == set(d3),
      "fase-1: %d linhas na tabela x %d no git; triagem: %d x %d (mesmos nomes)" % (len(t1), len(d1), len(t3), len(d3)))
sem = [p for p in d1 if not classes.get(p)]
conta(2, not sem and len(classes) == len(d1), "arquivos do diff sem classificação: %d" % len(sem))
base = lambda c: c.split(" (")[0]
cont = {}
for c in classes.values(): cont[base(c)] = cont.get(base(c), 0) + 1
conta(3, sum(cont.values()) == len(d1), "soma das classificações %s = %d (total do diff %d)" % (sorted(cont.items()), sum(cont.values()), len(d1)))
scr = sorted(p for p in d1 if p.endswith(".py") and not programa(p))
t2 = sorted(tabela("## Tabela 2")); t2 = [p for p in t2 if p != "rodar_suite_por_arquivo.py"]
conta(4, scr == t2, "scripts de documentos: %d no git, %d na tabela 2 (mesmos nomes); rodar_suite_por_arquivo.py à parte" % (len(scr), len(t2)))
prog = [p for p in d1 if programa(p) and p != "rodar_suite_por_arquivo.py"]
conta(5, not prog, "arquivos do programa no diff do fase-1 além do rodar_suite: %d" % len(prog))
# prova da gerente: nada fora da pasta Dentro mudou na obra desde a partida (HEAD de partida 48f1e09c)
fora = [p for p in nomes("48f1e09c", "HEAD") if not p.startswith(DENTRO)]
conta(6, not fora, "arquivos mudados na obra desde 48f1e09c fora da pasta Dentro: %d %s" % (len(fora), fora[:5]))
print("\n".join(saida)); sys.exit(0 if ok else 1)
