#!/bin/bash
# rodar.sh <nome da saída> <vezes> [nome do caso]: repete o caso no programa tirado do commit 7dbead27. As variáveis OLHEIRO_* passam adiante.
AQUI="$(cd "$(dirname "$0")" && pwd -W)"; P="$AQUI/../_tmp/programa"; S="$AQUI/../provas/$1.jsonl"
export QT_QPA_PLATFORM=offscreen PYTHONPATH="$AQUI" OLHEIRO_SAIDA="$S" OLHEIRO_VEZES="$2" PYTHONDONTWRITEBYTECODE=1
CASO="${3:-Ver de perto, comparando}"
cd "$P" && D:/programas/EditorImpressao/.venv/Scripts/python.exe -m pytest -p olheiro -p no:cacheprovider -q --tb=line --basetemp="$AQUI/../_tmp/base-$1" \
  tests/test_decisoes_d1188_ferramenta_que_falha.py -k "outras_janelas and $( [ "$CASO" = "Ver de perto, comparando" ] && echo comparando || echo "$CASO")" 2>&1 | tail -4
