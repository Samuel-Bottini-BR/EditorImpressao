"""Prova que nada mudou na cópia única do programa nem na pasta de dados de verdade do Samuel (ordem de 26/12, item 1).

Uso: python nada_mudou.py antes      (guarda a lista: caminho, tamanho e hora de cada arquivo)
     python nada_mudou.py depois     (compara e diz o que apareceu, sumiu ou mudou)
Só lê as duas pastas; a lista fica no rascunho. É a prova do "git status limpo": o git não roda na cópia única porque a
trava só deixa o agente rodar comandos na própria cópia. A pasta do Samuel pode mudar porque ELE está usando o programa:
se acusar, olhar o que mudou antes de concluir.
"""
import json
import os
import sys

from lugares import PROGRAMA, RASCUNHO

ALVOS = {"cópia única do programa": str(PROGRAMA),
         "dados do Samuel": os.path.join(os.environ["LOCALAPPDATA"], "EditorImpressao")}
GUARDADO = RASCUNHO / "nada_mudou.json"


def lista(pasta: str) -> dict:
    out = {}
    for base, _, arqs in os.walk(pasta):   # não entra em atalho de pasta (modelos)
        for a in arqs:
            c = os.path.join(base, a)
            s = os.stat(c)
            out[os.path.relpath(c, pasta)] = [s.st_size, s.st_mtime_ns]
    return out


agora = {n: lista(p) for n, p in ALVOS.items()}
if sys.argv[1] == "antes":
    GUARDADO.write_text(json.dumps(agora), encoding="utf-8")
    print({n: len(v) for n, v in agora.items()}, "arquivos anotados")
else:
    antes = json.loads(GUARDADO.read_text(encoding="utf-8"))
    for n, v in agora.items():
        a = antes[n]
        dif = sorted(k for k in set(a) | set(v) if a.get(k) != v.get(k))
        print(f"{n}: {len(v)} arquivos; mudaram, apareceram ou sumiram: {len(dif)} {dif[:15]}")
