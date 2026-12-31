#!/bin/bash
# Roda memoria_de_verdade.py, um passo de cada vez, cada um num processo novo. Uso: memoria_de_verdade.sh <saida.txt> passo:livro:folga_mb ...
AQUI="$(cd "$(dirname "$0")" && pwd -W)"; RAIZ="$(cd "$AQUI/../../.." && pwd -W)"
PY=D:/programas/EditorImpressao/.venv/Scripts/python.exe
SAIDA="$1"; shift
for par in "$@"; do
  IFS=: read -r passo livro folga <<<"$par"
  D="$AQUI/../_tmp/scratchpad/memoria/$passo-$livro-$folga-$$"; mkdir -p "$D"; cp "$AQUI/../_tmp/scratchpad/livros/$livro.pdf" "$D/livro.pdf"
  CONF_CODIGO="$RAIZ" CONF_DADOS="$D/dados" PYTHONUTF8=1 "$PY" "$AQUI/memoria_de_verdade.py" "$D/livro.pdf" "$passo" "$livro" "$folga" 2>"$D/erro.txt" | tee -a "$SAIDA"
  C="${PIPESTATUS[0]}"; [ "$C" = 0 ] || { echo "$passo $livro folga $folga MB: PAROU (código $C)"; tail -4 "$D/erro.txt"; } | tee -a "$SAIDA"
done
