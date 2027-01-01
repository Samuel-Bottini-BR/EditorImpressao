# gravar.sh <NN> <pdf> <caminho no destino> <avisos> <escolha> <corte> <IDs...>: guarda o registro de antes, grava e confere
NN=$1; PDF=$2; C=$3; A=$4; ES=$5; CO=$6; shift 6
cp "D:/Livros para imprimir/registro_edicao.csv" saida_edicao3c/registro-antes.csv; cp "D:/Livros para imprimir/colunas_da_planilha.csv" saida_edicao3c/colunas-antes.csv
if [ -n "$ES" ]; then python relatorios/edicao-livros-2026-12-23/programas/gravar_no_destino.py "$PDF" "$C" "$A" --escolha="$ES" --corte="$CO" "$@"; else python relatorios/edicao-livros-2026-12-23/programas/gravar_no_destino.py "$PDF" "$C" "$A" --corte="$CO" "$@"; fi
python saida_edicao3c/conf_grav.py "$NN" "$PDF"
