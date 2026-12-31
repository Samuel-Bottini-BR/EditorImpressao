# sh hoje.sh <nome> "<páginas do programa>": volta ao livro e lê o corte de hoje dessas páginas (fotos novas; as velhas vão para uma subpasta)
P=relatorios/conserto-dos-livros-2026-12-26/programas; PY="/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u"
J=saida_conserto/justo; g=$J/antes-$(date +%d-%H%M%S); mkdir -p $g; mv $J/*.png $J/*.json $J/livro.txt $g/ 2>/dev/null; printf $1 > $J/livro.txt
printf 'GUARDA["livro_nome"] = "%s"\nGUARDA["hoje"] = [%s]\nescreva("ok")\n' "$1" "$2" > saida_conserto/g.py
$PY $P/pedir.py saida_conserto/g.py 60 > /dev/null
$PY $P/rodar.py voltar | grep "tela:\|livro\|Trace"
$PY $P/pedir.py $P/pedidos/p47_corte_de_hoje.py 1500 | cut -c1-200
