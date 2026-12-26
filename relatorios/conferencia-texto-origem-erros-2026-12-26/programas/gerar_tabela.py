"""Monta a tabela pagina por pagina no ONDE-PAREI (entre as marcas) a partir de achados.txt, e faz as contas do relatorio.
Uso: gerar_tabela.py <dif.json> <achados.txt> <ONDE-PAREI.md>   (Da conferencia das Filosofias; mudou: os tipos deste livro e as contas.)"""
import collections, json, re, sys
from ligar_paginas import ligacao
sys.stdout.reconfigure(encoding="utf-8")
NOME = dict(FALTA="FALTA no digitado", SOBRA="SOBRA no digitado", SENTIDO="MUDA O SENTIDO", TROCA="trocado", NOTA="foi para o rodapé", letra="letra",
            acento="acento", pontuacao="pontuação", maiuscula="maiúscula", IMPRESSO="erro do impresso, certo no digitado")
ORDEM = list(NOME)
GRANDES = {"FALTA", "SOBRA", "SENTIDO", "TROCA", "NOTA"}

def ler(p): return [(l.rstrip("\n").split("\t") + ["", ""])[:4] for l in open(p, encoding="utf-8") if l.strip()]
def curto(t):
    w = t.split()
    return t if len(w) <= 26 else " ".join(w[:12]) + " [...] " + " ".join(w[-7:]) + f" ({len(w)} palavras)"
def linha(l):
    _, t, a, b = l; a, b = curto(a).replace("|", "/"), curto(b).replace("|", "/")
    if t in ("FALTA",): return f"{NOME[t]}: {a}"
    if t == "SOBRA": return f"{NOME[t]}: {b}"
    if t == "NOTA": return f"{NOME[t]}: {a} ({b})"
    return f"{NOME[t]}: {a} → {b}"

if __name__ == "__main__":
    dif, ach, onde = sys.argv[1:]; L = ler(ach); lig = ligacao(json.load(open(dif, encoding="utf-8")))
    por = collections.defaultdict(list)
    for l in L: por[int(l[0])].append(l)
    T = ["| folha | página do impresso | página do digitado | resultado |", "|---|---|---|---|",
         "| 1 | lista das obras do autor (do nº 40 em diante) | não tem | FALTA no digitado |",
         "| 1 e 2 | índice (p. 11 e 12) | 1 e 2 | os mesmos títulos, na mesma ordem; FALTA no digitado o número das páginas; o impresso repete \"Dos Conceitos\" |"]
    conta = collections.Counter()
    for pg in [13] + list(range(14, 213)):
        if 14 <= pg <= 19:
            if pg == 14: T.append("| — | 14 a 19 | 2 a 6 | a folha falta no impresso: não dá para conferir |")
            continue
        f = 2 if pg == 13 else (pg - 14) // 2; a, b, n = lig.get(pg, (0, 0, 0))
        d = "não está" if pg == 210 else (str(a) if a == b else f"{a} e {b}" if b == a + 1 else f"{a} a {b}")
        x = sorted(por.get(pg, []), key=lambda l: ORDEM.index(l[1])); tp = {l[1] for l in x}
        conta["igual" if not x else "grande" if tp & GRANDES else "pequena"] += 1
        T.append(f"| {f} | {pg} | {d} | {'igual' if not x else '; '.join(linha(l) for l in x)} |")
    T.append("| 99 | 213 (verso) | — | em branco |")
    s = open(onde, encoding="utf-8").read()
    s = re.sub(r"(?s)<!-- tabela -->.*?<!-- fim da tabela -->", lambda m: "<!-- tabela -->\n" + "\n".join(T) + "\n<!-- fim da tabela -->", s)
    open(onde, "w", encoding="utf-8", newline="\n").write(s)
    print(conta, collections.Counter(l[1] for l in L))
    pal = lambda t: len(re.sub(r"\([^)]*\)$", "", t).split())
    F = [(pal(l[2]), l) for l in L if l[1] == "FALTA"]
    print("palavras nas faltas ~", sum(n for n, _ in F), "faltas de 30+ palavras:", sum(n >= 30 for n, _ in F), "em paginas", len({l[0] for n, l in F if n >= 30}))
    print(sorted(((n, l[0]) for n, l in F), reverse=True)[:25])
    print([pg for pg in range(20, 213) if por.get(pg) and not {l[1] for l in por[pg]} & GRANDES], [l for l in L if l[1] not in NOME])
