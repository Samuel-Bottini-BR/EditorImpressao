#!/bin/sh
# O fim do refazer.sh sem o arrastar (continuação 5): para quando as alças já foram arrastadas noutro comando.
#   sh processar_e_medir.sh <arquivo do livro> <nome> <variante>
P=relatorios/edicao-livros-2026-12-23/programas
PY="/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u"
export PYTHONIOENCODING=utf-8
$PY $P/rodar.py processar "$2" $3 > saida_edicao3c/processar-$2.log
grep "a desenhar\|mosaicos: \[." saida_edicao3c/processar-$2.log
$PY $P/pedir.py $P/pedidos/q_quem_manda.py
sh $P/fechar.sh pdf "$1" "$2" $3 | grep -v "folha-..\.png"
