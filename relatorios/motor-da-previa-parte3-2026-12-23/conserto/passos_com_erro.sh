#!/bin/bash
# Roda passos_com_erro.py: um passo de cada vez, cada um numa pasta de dados nova do rascunho. Uso: passos_com_erro.sh <saida> passo:livro ...
AQUI="$(cd "$(dirname "$0")" && pwd -W)"; RAIZ="$(cd "$AQUI/../../.." && pwd -W)"
PY=D:/programas/EditorImpressao/.venv/Scripts/python.exe
SAIDA="$1"; shift
for par in "$@"; do
  passo="${par%%:*}"; livro="${par##*:}"
  D="$AQUI/../_tmp/scratchpad/passos/$passo-$livro-$$"; mkdir -p "$D"
  cp "$AQUI/../_tmp/scratchpad/livros/$livro.pdf" "$D/livro.pdf"
  for q in erro reabrir; do
    CONF_CODIGO="$RAIZ" CONF_DADOS="$D/dados" PYTHONUTF8=1 "$PY" "$AQUI/passos_com_erro.py" $q "$passo" "$D/livro.pdf" 2>"$D/$q.txt" | tee -a "$SAIDA" || true
    [ "${PIPESTATUS[0]}" = 0 ] || { echo "$passo $livro $q: PAROU"; tail -5 "$D/$q.txt"; } | tee -a "$SAIDA"
  done
done
