r"""Lista os pares de cópias repetidas (resposta 3 do Samuel: "Guardar a lista dos 12 pares (onde está cada cópia) para
a limpeza no passo das regras").

Por programa, direto do git: para cada um dos 1200 "trazer igual" (lista em listas/trazer_igual.nul), pega a soma do
git dele no `fase-1` e procura, na árvore da obra no commit de partida (5cebbf39, antes da junção), outro caminho com a
mesma soma. Grava ../copias-repetidas.md (caminho trazido · caminho onde já existia igual · a soma). Esperado: 12
arquivos trazidos com cópia (o inventário mostrou só a primeira cópia de cada um; alguns têm mais de uma, e todas
entram na lista).

Seguro mudar: o texto do relatório. Arriscado: comparar com a árvore depois da junção (os próprios trazidos dariam par).
Uso: python copias_repetidas.py   (de dentro da cópia juncao)
"""
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
FASE1 = "0c2ad7098d1de2f510f65fcc7024eba828e2417f"
PARTIDA = "5cebbf3974b919a1bdce4d1f23f699fb4ccbb69f"
SAIDA = os.path.join(os.path.dirname(AQUI), "copias-repetidas.md")


def arvore(commit):
    """{caminho: soma} de todos os arquivos do commit (git ls-tree -r -z)."""
    dados = subprocess.run(["git", "ls-tree", "-r", "-z", commit], capture_output=True, check=True).stdout
    saida = {}
    for item in dados.split(b"\0"):
        if not item:
            continue
        meta, caminho = item.split(b"\t", 1)
        saida[caminho.decode("utf-8")] = meta.split()[2].decode()
    return saida


def main():
    lista = [p for p in open(os.path.join(AQUI, "listas", "trazer_igual.nul"), "rb").read().decode("utf-8").split("\0")
             if p]
    f1, obra = arvore(FASE1), arvore(PARTIDA)
    por_soma = {}
    for caminho, soma in obra.items():
        por_soma.setdefault(soma, []).append(caminho)
    pares = []
    for caminho in lista:
        soma = f1[caminho]
        for outro in sorted(por_soma.get(soma, [])):
            if outro != caminho:
                pares.append((caminho, outro, soma))
    linhas = ["# Cópias repetidas — os pares (resposta 3 do Samuel, 30/11/2026)\n",
              "Tirado por programa (`scripts/copias_repetidas.py`): cada arquivo trazido do `fase-1` que já existia, "
              "com a mesma soma do git, em outro caminho da obra (commit de partida `5cebbf39`). Trazidos assim mesmo "
              "(\"Trazer assim mesmo\"); a lista fica para a limpeza no passo das regras.\n",
              f"**Pares: {len(pares)}** (arquivos trazidos com cópia: {len(set(p[0] for p in pares))}). O inventário "
              "mostrou só a primeira cópia de cada arquivo; três deles têm mais de uma cópia na obra "
              "(`escolha-B-tamanho-do-scan.png` 2, `menus.py` 3, `base.py` 2), por isso há mais pares que arquivos.\n",
              "| # | Caminho trazido (do `fase-1`) | Onde já existia igual (obra) | Soma do git |",
              "|---|---|---|---|"]
    for i, (a, b, s) in enumerate(pares, 1):
        linhas.append(f"| {i} | `{a}` | `{b}` | `{s[:12]}` |")
    with open(SAIDA, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas) + "\n")
    print("pares:", len(pares))
    return 0 if len(set(p[0] for p in pares)) == 12 else 1


if __name__ == "__main__":
    sys.exit(main())
