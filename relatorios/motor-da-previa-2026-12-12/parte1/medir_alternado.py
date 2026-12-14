"""Os tempos e a memoria, antes e depois do motor, alternados na mesma maquina (item 3 da ordem).

Roda medir.py com o codigo de antes (_tmp/antes, o do commit e46be347 tirado do git) e com o desta copia, um de cada vez,
VOLTAS vezes cada: tela (os tempos), memoria com o livro de 32 paginas e memoria com o mesmo livro repetido ate 96. Nenhum
outro teste pode estar rodando. Cada rodada fica em _tmp/medidas/ e nao e refeita se ja existe.

No fim grava tempos.json (aqui ao lado): de cada acao, a mediana das rodadas, em segundos, e o vai-e-vem (a menor e a
maior); da memoria, o maximo de cada rodada, em MB; e escreve as tabelas.

Uso (da raiz da copia): python relatorios/motor-da-previa-2026-12-12/parte1/medir_alternado.py [VOLTAS]
"""
from __future__ import annotations

import json
import os
import statistics
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
MEDIDAS = RAIZ / "_tmp" / "medidas"
CODIGOS = {"antes": RAIZ / "_tmp" / "antes", "depois": RAIZ}
# (a medida, os argumentos de medir.py)
MEDIR = {"tela": ["tela"], "memoria32": ["memoria", "1"], "memoria96": ["memoria", "3"]}


def rodar(volta: int, qual: str, codigo: str) -> dict:
    saida = MEDIDAS / f"{qual}-{codigo}-{volta}.json"
    if not saida.exists():
        conta, *resto = MEDIR[qual]
        with open(saida.with_suffix(".txt"), "w", encoding="utf-8") as registro:
            subprocess.run([sys.executable, str(AQUI / "medir.py"), conta, str(saida), *resto], check=True, cwd=RAIZ,
                           env=dict(os.environ, EDITOR_CODIGO=str(CODIGOS[codigo]), PYTHONUTF8="1"), stdout=registro,
                           stderr=subprocess.STDOUT)
        print("feito", saida.name, flush=True)
    return json.loads(saida.read_text(encoding="utf-8"))


def main() -> None:
    voltas = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    MEDIDAS.mkdir(parents=True, exist_ok=True)
    feitas: dict = {}
    for volta in range(1, voltas + 1):
        for qual in MEDIR:
            for codigo in CODIGOS if volta % 2 else reversed(CODIGOS):       # quem vai primeiro tambem alterna
                feitas.setdefault((qual, codigo), []).append(rodar(volta, qual, codigo))

    tempos: dict = {}
    for codigo in CODIGOS:
        for acao in feitas["tela", codigo][0]["resumo"]:
            for parte in ("clique", "aparece", "tudo pronto"):
                valores = [r["resumo"][acao][parte] for r in feitas["tela", codigo]]
                tempos.setdefault(acao, {}).setdefault(parte, {})[codigo] = {
                    "mediana": round(statistics.median(valores), 3), "menor": min(valores), "maior": max(valores)}
        for acao in tempos:                  # ate aparecer, em cada uma das seis paginas (na ordem de medir.tela)
            das_voltas = [r["medidas"][acao] for r in feitas["tela", codigo]]
            tempos[acao].setdefault("aparece, pagina por pagina", {})[codigo] = [
                round(statistics.median(v[i][1] for v in das_voltas), 2) for i in range(len(das_voltas[0]))]
    memoria = {qual: {codigo: [r["pico_mb"] for r in feitas[qual, codigo]] for codigo in CODIGOS}
               for qual in ("memoria32", "memoria96")}
    (AQUI / "tempos.json").write_text(json.dumps({"tempos": tempos, "memoria": memoria}, indent=1, ensure_ascii=False),
                                      encoding="utf-8")
    for parte in ("clique", "aparece", "tudo pronto"):
        print(f"\n{parte}: acao | antes (menor a maior) | depois (menor a maior)")
        for acao, partes in tempos.items():
            print(f"{acao} | " + " | ".join("{mediana:.2f} ({menor:.2f} a {maior:.2f})".format(**partes[parte][c])
                                           for c in CODIGOS))
    print("\nmemoria maxima, MB:", json.dumps(memoria, indent=1))


if __name__ == "__main__":
    main()
