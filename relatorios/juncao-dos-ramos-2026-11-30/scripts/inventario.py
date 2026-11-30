# -*- coding: utf-8 -*-
"""Gera inventario.md da juncao dos ramos (passo 0, item 1). SO LE o git; grava apenas inventario.md
na pasta pai. Programa = core/, ui/, tests/, regras_dos_agentes/, ganchos/ e .py da raiz (Adendo 1, A1).
Seguro mudar: textos das notas. Arriscado: a regra de classificacao (conferir.py recalcula por outro caminho)."""
import subprocess, os, collections
PARTIDA = "66a91d44"; F1 = "fase-1"; OB = "obra-2026-10-26"; TR = "triagem-regras-2026-11-27"; TRBASE = "336d2a37"
PLANO2 = r"D:\programas\EditorImpressao-arquivos\plano-24-09-2026"
PRINC = r"D:\programas\EditorImpressao"
AQUI = os.path.dirname(os.path.abspath(__file__)); PASTA = os.path.dirname(AQUI); RAIZ = os.path.dirname(os.path.dirname(PASTA))


def git(*a, cwd=None):
    r = subprocess.run(["git"] + list(a), capture_output=True, cwd=cwd or RAIZ)
    if r.returncode:
        raise SystemExit("git falhou: %s\n%s" % (a, r.stderr.decode("utf8", "replace")))
    return r.stdout


def txt(*a, cwd=None):
    return git(*a, cwd=cwd).decode("utf8", "replace")


def arvore(ref):
    d = {}
    for l in git("ls-tree", "-r", "-z", ref).split(b"\0"):
        if not l:
            continue
        meta, p = l.split(b"\t", 1)
        d[p.decode("utf8", "replace")] = meta.split()[2].decode()
    return d


def diff_status(a, b):
    campos = [x.decode("utf8", "replace") for x in git("diff", "--name-status", "-M", "-z", a, b).split(b"\0")]
    res = []; i = 0
    while i < len(campos) and campos[i]:
        s = campos[i]
        if s[0] in "RC":
            res.append((s[0], campos[i + 2], campos[i + 1])); i += 3
        else:
            res.append((s[0], campos[i + 1], None)); i += 2
    return res


def eh_programa(p):
    return p.split("/")[0] in ("core", "ui", "tests", "regras_dos_agentes", "ganchos") or ("/" not in p and p.endswith(".py"))


def numstat(a, b, p):
    o = txt("diff", "--numstat", a, b, "--", p).split()
    return (o[0], o[1]) if len(o) >= 2 else ("0", "0")


def titulos_novos(p):
    t = txt("diff", "-U0", PARTIDA, F1, "--", p).splitlines()
    return [l[1:].strip()[:70] for l in t if l.startswith("+#")][:2]


tF, tO, tT = arvore(F1), arvore(OB), arvore(TR)
f1 = diff_status(PARTIDA, F1); ob = diff_status(PARTIDA, OB)
obst = {p: s for s, p, _ in ob}
obpaths = collections.defaultdict(list)
for p, h in tO.items():
    obpaths[h].append(p)
VAZIO = "e69de29bb2d1d6434b8b29ae775ad8c10b61d4d1"
linhas1 = []; classes = collections.Counter(); scripts = []
for s, p, antigo in sorted(f1, key=lambda x: x[1]):
    st_ob = obst.get(p, "nada")
    hF, hO = tF.get(p), tO.get(p)
    if st_ob == "nada":
        outro = [q for q in obpaths.get(hF, []) if hF != VAZIO and q != p]
        if hO is not None and hO == hF:
            cl, nota = "não trazer", "a obra já tem este arquivo igual (mesma soma)"
        else:
            cl, nota = "trazer igual", "mudou só no fase-1"
            if outro:
                nota += "; atenção: a obra já tem cópia de mesma soma em " + outro[0] + " (o Samuel decide se vira uma só)"
    else:
        if hF is not None and hF == hO:
            cl, nota = "não trazer", "mudou nos dois, mas ficou igual (mesma soma): nada a trazer"
        else:
            a1, d1 = numstat(PARTIDA, F1, p); a2, d2 = numstat(PARTIDA, OB, p); a3, d3 = numstat(OB, F1, p)
            tit = titulos_novos(p)
            cl = "juntar à mão"
            nota = "fase-1 +%s/-%s linhas, obra +%s/-%s; hoje as duas versões diferem em +%s/-%s" % (a1, d1, a2, d2, a3, d3)
            if tit:
                nota += "; o fase-1 acrescentou: " + " | ".join(tit)
    if p == "rodar_suite_por_arquivo.py":
        cl, nota = "dúvida para o Samuel", "ver tabela 2 (.py da raiz é 'programa' pelo Adendo 1, A1)"
    elif p == ".claude/m.txt":
        cl, nota = "não trazer", "proposta: sobra de mensagem de commit (270 bytes), não é documento"
    elif eh_programa(p):
        cl = cl + " (ALERTA: arquivo do programa)"
    classes[cl] += 1
    if p.endswith(".py") and not eh_programa(p):
        scripts.append((p, cl, hF))
    linhas1.append((p, s + (" <- " + antigo if antigo else ""), st_ob, cl, nota.replace("|", "/")))

tr = diff_status(TRBASE, TR)
tr_fora = [p for _, p, _ in tr if not p.startswith("relatorios/triagem-das-regras-2026-11-27/")]
solt = txt("status", "--porcelain", "--untracked-files=all", cwd=PRINC).splitlines()


def hash_raw(path, crlf=False):
    b = open(path, "rb").read()
    if crlf:
        b = b.replace(b"\r\n", b"\n")
    return subprocess.run(["git", "hash-object", "--stdin"], input=b, capture_output=True, cwd=RAIZ).stdout.decode().strip()


t5 = []
for raiz, _, fs in os.walk(PLANO2):
    for f in sorted(fs):
        full = os.path.join(raiz, f); rel = os.path.relpath(full, PLANO2).replace("\\", "/")
        caminho = "docs/plano/" + rel
        h0, h1 = hash_raw(full), hash_raw(full, True)

        def cmp(arv):
            h = arv.get(caminho)
            if h is None:
                return "não existe"
            if h == h0:
                return "igual"
            if h == h1:
                return "igual (só fim de linha)"
            return "diferente"
        t5.append((rel, cmp(tF), cmp(tO)))
t5.sort()

R = []; w = R.append
w("# Inventário da junção dos ramos — passo 0, item 1 (30/11/2026)\n")
w("Só leitura do git. Nada foi trazido de um ramo para o outro. Pontas: partida `66a91d44`; fase-1 `%s`; obra `%s`; triagem `%s`.\n"
  % (git("rev-parse", F1).decode()[:8], git("rev-parse", OB).decode()[:8], git("rev-parse", TR).decode()[:8]))
w("## Resumo (contagens tiradas do programa `scripts/inventario.py`)\n")
w("| Tabela | Arquivos |\n|---|---|\n| 1 — fase-1 (mudou desde 66a91d44) | %d |\n| 2 — scripts de documentos (dentro da tabela 1) | %d |\n"
  "| 3 — triagem | %d |\n| 4 — soltos fora do git | %d |\n| 5 — segunda cópia do plano | %d |\n| (referência) mudou na obra desde a partida | %d |\n"
  % (len(linhas1), len(scripts), len(tr), len(solt), len(t5), len(ob)))
w("Classificação da tabela 1: " + ", ".join("%s = %d" % (k, v) for k, v in sorted(classes.items())) + ".\n")
w("@@LISTAS@@")
w("\n## Tabela 1 — fase-1\n")
w("| Caminho | fase-1 | obra no mesmo caminho | Classificação | Nota |\n|---|---|---|---|---|")
for p, s, o, c, n in linhas1:
    w("| `%s` | %s | %s | %s | %s |" % (p, s, o, c, n))
w("\n## Tabela 2 — scripts de documentos (`.py` do diff do fase-1 fora do programa)\n")
w("| Caminho | Classificação |\n|---|---|")
for p, c, _ in scripts:
    w("| `%s` | %s |" % (p, "trazer igual (A1)" if c == "trazer igual" else c))
w("\nLinha separada:\n\n| Caminho | O que faz | Classificação |\n|---|---|---|")
w("| `rodar_suite_por_arquivo.py` | @@DOC@@ | dúvida para o Samuel (a obra tem igual ou parecido? %s) |"
  % ("sim" if "rodar_suite_por_arquivo.py" in tO else "não: nenhum arquivo com esse nome na obra"))
w("\n## Tabela 3 — triagem (`%s` → `3fbea37c`)\n" % TRBASE)
w("Arquivos fora de `relatorios/triagem-das-regras-2026-11-27/`: **%d**. Proposta: trazer igual.\n" % len(tr_fora))
w("| Caminho | Status | Já existe na obra? | Proposta |\n|---|---|---|---|")
for s, p, _ in tr:
    w("| `%s` | %s | %s | trazer igual |" % (p, s, "sim" if p in tO else "não"))
w("\n## Tabela 4 — soltos fora do git na pasta principal (só os nomes)\n")
w("| Situação | Caminho | Proposta |\n|---|---|---|")
for l in solt:
    p = l[3:]
    w("| `%s` | `%s` | %s |" % (l[:2], p, "não trazer (plano, passo 0; tem segredo; não aberto)" if p.startswith("relatorios/disco-c/") else "a decidir pelo Samuel"))
w("\n## Tabela 5 — segunda cópia do plano (`plano-24-09-2026`, fora do git)\n")
w("| Arquivo | Em `docs/plano/` do fase-1 | Em `docs/plano/` da obra |\n|---|---|---|")
for rel, a, b in t5:
    w("| `%s` | %s | %s |" % (rel, a, b))

juntar = [(p, n) for p, s, o, c, n in linhas1 if c.startswith("juntar")]
naot = [(p, n) for p, s, o, c, n in linhas1 if c.startswith("não")]
L = ["\n### Juntar à mão (%d)\n" % len(juntar)] + ["- `%s` — %s" % x for x in juntar]
L += ["\n### Não trazer (proposta, %d)\n" % len(naot)] + ["- `%s` — %s" % x for x in naot]
L += ["- `relatorios/disco-c/` (4 arquivos soltos, fora do git) — tem segredo"]
L += ["\n### Dúvida para o Samuel\n", "- `rodar_suite_por_arquivo.py` (raiz do fase-1)"]
nprog = sum(1 for p, *_ in linhas1 if eh_programa(p) and p != "rodar_suite_por_arquivo.py")
L += ["\n### O que não deu para conferir\n",
      "- Soltos: só a pasta principal foi olhada; as pastas ignoradas de propósito (`gabarito/`, `modelos/`) ficam fora, como a ordem manda.",
      "- Arquivos do programa no diff do fase-1 (fora `rodar_suite_por_arquivo.py`): %d." % nprog]

try:
    ini = txt("show", F1 + ":rodar_suite_por_arquivo.py").splitlines()[:15]
    doc = " ".join(l.strip("#\" '") for l in ini if l.strip())[:220].replace("|", "/")
except SystemExit:
    doc = "?"
saida = "\n".join(R).replace("@@LISTAS@@", "\n".join(L)).replace("@@DOC@@", doc)
open(os.path.join(PASTA, "inventario.md"), "w", encoding="utf8", newline="\n").write(saida + "\n")
print(len(linhas1), dict(classes), len(scripts), len(tr), len(tr_fora), len(solt), len(t5), len(ob), nprog)
