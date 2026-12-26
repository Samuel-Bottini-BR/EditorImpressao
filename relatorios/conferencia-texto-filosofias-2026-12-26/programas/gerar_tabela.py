"""A tabela pagina por pagina do livro impresso, gravada no ONDE-PAREI entre as duas marcas.
Uso: gerar_tabela.py <dif.json> <achados.tsv> <ONDE-PAREI.md>. Junta os achados (decididos na imagem) com a ligacao das
paginas; pagina do miolo sem nenhum texto lido so vale como "em branco" se estiver em VAZIAS, que foram abertas e olhadas."""
import json, sys
from collections import Counter
from ligar_paginas import ligacao
sys.stdout.reconfigure(encoding="utf-8")
VAZIAS = {78, 110, 142, 148, 156, 164, 184, 222, 242}
NOME = {"FALTA": "FALTA no digitado", "SENTIDO": "MUDA A FRASE", "NOTA": "SOBRA no digitado", "acrescimo": "SOBRA no digitado",
        "letra": "letra", "acento": "acento", "pontuacao": "pontuação", "maiuscula": "maiúscula", "DUVIDA": "não deu para ler",
        "IMPRESSO": "erro do impresso, certo no digitado"}
D = json.load(open(sys.argv[1], encoding="utf-8")); lig = ligacao(D)
achados = [l.split("\t") for l in open(sys.argv[2], encoding="utf-8").read().splitlines()]
por = {}
for pg, tipo, imp, dig in achados: por.setdefault(int(pg), []).append(f"{NOME[tipo]}: {imp} → {dig}".replace("|", "/"))
sai = ["| folha | página do impresso | página do digitado | resultado |", "|---|---|---|---|",
       "| 1 | folha de rosto | 1 | diferente: o digitado não tem a editora, o endereço nem a cidade |",
       "| 2 | edições e advertência ao leitor | 2 | a advertência é igual; faltam no digitado as datas das edições |",
       "| 2 e 3 | lista das obras do autor | não tem | FALTA no digitado |", "| 3 | índice | não tem | FALTA no digitado |"]
conta = Counter()
for p in range(13, 250):
    folha = (p - 4) // 2
    if p not in lig:
        if p not in VAZIAS: sys.exit(f"pagina {p} sem texto e fora da lista das que foram olhadas")
        conta["em branco"] += 1; sai.append(f"| {folha} | {p} | - | em branco |"); continue
    a, b, _ = lig[p]; r = por.get(p)
    conta["com diferença" if r else "igual"] += 1
    sai.append(f"| {folha} | {p} | {a if a == b else f'{a} e {b}' if b == a + 1 else f'{a} a {b}'} | {'; '.join(r) if r else 'igual'} |")
t = open(sys.argv[3], encoding="utf-8").read(); i, f = "<!-- tabela -->", "<!-- fim da tabela -->"
antes, resto = t.split(i); depois = resto.split(f)[1]
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(antes + i + "\n" + "\n".join(sai) + "\n" + f + depois)
print(dict(conta), dict(Counter(a[1] for a in achados)))
