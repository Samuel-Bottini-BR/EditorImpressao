#!/bin/sh
# As últimas medidas do PDF escolhido, antes de gravar (continuação 5, 31/12): os programas dos revisores, as páginas borradas,
# o pé de todas as páginas, os pontos por polegada contra o original e a folha de contato. Só lê; escreve em saida_edicao3b/.
#   sh medir_final.sh <arquivo do livro sem .pdf> <nome no programa> <variante>
P=relatorios/edicao-livros-2026-12-23/programas
PY="/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u"
export PYTHONIOENCODING=utf-8
F=D:/programas/EditorImpressao-arquivos/projetos-dos-livros
S=saida_edicao3b/final/$2; mkdir -p $S
sh $P/revisores/rodar.sh "$1" "$2" "$3" | cut -c1-600
echo "== borrados"; $PY $P/borrados.py $F/pdfs/$2-$3.pdf $S/borrados.json 8
echo "== pontos"; $PY $P/pontos.py $F/livros/$1.pdf $F/pdfs/$2-$3.pdf saida_edicao3b/mapas/$2-$3.json $S/pontos.json | tail -6 | cut -c1-600
echo "== pé"; $PY $P/pe_das_paginas.py $F/pdfs/$2-$3.pdf $S/pe | tail -4
echo "== perdas"; $PY $P/perdas.py $F/livros/$1.pdf $F/pdfs/$2-$3.pdf saida_edicao3b/mapas/$2-$3.json $S/perdas | tail -6 | cut -c1-900
echo "MEDIDO"
