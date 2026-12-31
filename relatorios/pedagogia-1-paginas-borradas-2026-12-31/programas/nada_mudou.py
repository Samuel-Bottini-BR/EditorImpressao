"""Prova que nada mudou na cópia única do programa nem na pasta de dados de verdade do Samuel (ordem de 26/12, item 1).

Uso: python nada_mudou.py antes      (guarda a lista: caminho, tamanho e hora de cada arquivo)
     python nada_mudou.py depois     (compara e diz o que apareceu, sumiu ou mudou)
Só lê as duas pastas; a lista fica no rascunho. É a prova do "git status limpo": o git não roda na cópia única porque a
trava só deixa o agente rodar comandos na própria cópia. A pasta do Samuel pode mudar porque ELE está usando o programa:
se acusar, olhar o que mudou antes de concluir. O mesmo vale para a pasta de dados do outro agente (30/12, dois agentes na
cópia única): ela muda porque ELE trabalha; o que não pode aparecer ali é livro meu.
"""
import json
import os
import sys

from lugares import DADOS, DADOS_DO_OUTRO, PROGRAMA, RASCUNHO

ALVOS = {"cópia única do programa": str(PROGRAMA),
         "dados do Samuel": os.path.join(os.environ["LOCALAPPDATA"], "EditorImpressao"),
         "dados do outro agente": str(DADOS_DO_OUTRO),
         # os outros projetos de `dados`: só o pedagogia-1, o historico.json e o configuracoes.json podem aparecer aqui
         "dados (onde trabalho)": str(DADOS)}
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
        # por pasta de projeto, para se ver de que livro é cada mudança (a do outro agente muda o tempo todo)
        livros = sorted({k.split(os.sep)[2] if k.count(os.sep) > 2 and "projetos" in k else k for k in dif})
        print(f"{n}: {len(v)} arquivos; mudaram, apareceram ou sumiram: {len(dif)} {livros[:25]}")
