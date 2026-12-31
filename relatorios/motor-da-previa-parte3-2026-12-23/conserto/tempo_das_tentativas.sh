#!/bin/bash
# Roda tempo_das_tentativas.py, um passo de cada vez, cada um num processo novo. Uso: tempo_das_tentativas.sh <saida.txt> passo:livro ...
AQUI="$(cd "$(dirname "$0")" && pwd -W)"; RAIZ="$(cd "$AQUI/../../.." && pwd -W)"
PY=D:/programas/EditorImpressao/.venv/Scripts/python.exe
SAIDA="$1"; shift
for par in "$@"; do
  passo="${par%%:*}"; livro="${par##*:}"
  D="$AQUI/../_tmp/scratchpad/tempo/$passo-$livro-$$"; mkdir -p "$D"; cp "$AQUI/../_tmp/scratchpad/livros/$livro.pdf" "$D/livro.pdf"
  CONF_CODIGO="$RAIZ" CONF_DADOS="$D/dados" PYTHONUTF8=1 "$PY" "$AQUI/tempo_das_tentativas.py" "$D/livro.pdf" "$passo" "$livro" 2>"$D/erro.txt" | tee -a "$SAIDA"
  [ "${PIPESTATUS[0]}" = 0 ] || { echo "$passo $livro: PAROU"; tail -5 "$D/erro.txt"; } | tee -a "$SAIDA"
done
