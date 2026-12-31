#!/bin/bash
# Roda livro_todo_com_erro.py, um caso de cada vez, cada um numa pasta de dados nova. Uso: livro_todo_com_erro.sh <saida.txt> <livro> caso ...
AQUI="$(cd "$(dirname "$0")" && pwd -W)"; RAIZ="$(cd "$AQUI/../../.." && pwd -W)"
PY=D:/programas/EditorImpressao/.venv/Scripts/python.exe
SAIDA="$1"; LIVRO="$2"; shift 2
for caso in "$@"; do
  D="$AQUI/../_tmp/scratchpad/automatico/$caso-$$"; mkdir -p "$D"
  cp "$AQUI/../_tmp/scratchpad/livros/$LIVRO.pdf" "$D/livro.pdf"
  CONF_CODIGO="$RAIZ" CONF_DADOS="$D/dados" PYTHONUTF8=1 "$PY" "$AQUI/livro_todo_com_erro.py" "$caso" "$D/livro.pdf" "$D/saida.json" 2>"$D/erro.txt" | tee -a "$SAIDA"
  [ "${PIPESTATUS[0]}" = 0 ] || { echo "$caso: PAROU"; tail -5 "$D/erro.txt"; } | tee -a "$SAIDA"
done
