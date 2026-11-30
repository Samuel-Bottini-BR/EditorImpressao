r"""Copia a cópia do plano do Samuel para historico/plano-24-09-2026/ na cópia juncao (passo 6 da ordem da junção).

- Origem (SÓ LEITURA, nunca grava nem apaga lá): D:\programas\EditorImpressao-arquivos\plano-24-09-2026
- Destino: <cópia juncao>\historico\plano-24-09-2026\ , mesma árvore de pastas, arquivo por arquivo (bytes iguais).
- Recusa começar se o destino já existir (não mistura com nada) e se a origem tiver junção/atalho de pasta.
- No fim confere: mesma quantidade de arquivos e, para cada um, os mesmos bytes (comparação byte a byte).
- Não roda `git add`: isso é feito à parte, e a prova 2 (conferir_juncao.py) compara a soma do git.

Seguro mudar: nada. Arriscado: trocar a origem/destino, ou usar mover em vez de copiar (a origem é do Samuel).
Uso: python copiar_plano.py   (de dentro da cópia juncao)
"""
import filecmp
import os
import shutil
import sys

ORIGEM = r"D:\programas\EditorImpressao-arquivos\plano-24-09-2026"
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
DESTINO = os.path.join(RAIZ, "historico", "plano-24-09-2026")


def main():
    if not os.path.isfile(os.path.join(RAIZ, "CLAUDE.md")) or not RAIZ.lower().endswith(r"worktrees\juncao"):
        print("PARADO: raiz inesperada", RAIZ)
        return 1
    if os.path.exists(DESTINO):
        print("PARADO: o destino já existe", DESTINO)
        return 1
    arquivos = []
    for raiz, pastas, nomes in os.walk(ORIGEM):
        for p in pastas:
            cp = os.path.join(raiz, p)
            if os.path.islink(cp) or (hasattr(os.path, "isjunction") and os.path.isjunction(cp)):
                print("PARADO: junção/atalho na origem", cp)
                return 1
        for n in nomes:
            arquivos.append(os.path.relpath(os.path.join(raiz, n), ORIGEM))
    for rel in arquivos:
        alvo = os.path.join(DESTINO, rel)
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        shutil.copyfile(os.path.join(ORIGEM, rel), alvo)
    # conferência byte a byte
    copiados = []
    for raiz, _p, nomes in os.walk(DESTINO):
        for n in nomes:
            copiados.append(os.path.relpath(os.path.join(raiz, n), DESTINO))
    diferentes = [r for r in arquivos if not filecmp.cmp(os.path.join(ORIGEM, r), os.path.join(DESTINO, r), shallow=False)]
    print("origem:", len(arquivos), "destino:", len(copiados), "a mais:", sorted(set(copiados) - set(arquivos)),
          "a menos:", sorted(set(arquivos) - set(copiados)), "bytes diferentes:", diferentes)
    return 0 if (len(arquivos) == len(copiados) == 785 and not diferentes) else 1


if __name__ == "__main__":
    sys.exit(main())
