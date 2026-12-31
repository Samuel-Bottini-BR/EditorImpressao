#!/bin/bash
# NOME= CODIGO= INICIO= para medir outro código
# cai_ou_nao.sh <saida> <trabalhadores> <folga>...: uma rodada por folga, uma de cada vez, com o código de saída do processo
B="$(cd "$(dirname "$0")/.." && pwd -W)"; S="$1"; W="$2"; shift 2; n=${INICIO:-0}
for f in "$@"; do n=$((n+1)); D="$B/_tmp/scratchpad/cai/${NOME:-agora}-$f-$W-$n"; mkdir -p "$D"; cp "$B/_tmp/scratchpad/livros/marial_1a16.pdf" "$D/livro.pdf"
 until [ $(awk '/MemFree/{print $2}' /proc/meminfo) -ge 3145728 ]; do sleep 5; done
 CONF_CODIGO="${CODIGO:-$B/../..}" CONF_DADOS="$D/dados" PYTHONUTF8=1 D:/programas/EditorImpressao/.venv/Scripts/python.exe "$B/conserto/cai_ou_nao.py" "$D/livro.pdf" $f $W 2>"$D/erro.txt" >>"$S"
 echo "  rodada $n: código de saída $?" >>"$S"; done; [ -n "$NOME" ] || echo fim >>"$S"
