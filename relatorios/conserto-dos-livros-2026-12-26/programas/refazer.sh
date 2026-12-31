#!/bin/sh
# Depois do `rodar.py justo` e de eu olhar os alvos (continuação 3): arrasta as alças, processa de novo e mede tudo.
#   sh refazer.sh <arquivo do livro> <nome> [variante nova, de fábrica conteudo2]
# Para se alguma página não conferir ou se a lista "Antes de processar" tiver página que eu ainda não abri.
P=relatorios/conserto-dos-livros-2026-12-26/programas
PY="/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u"
export PYTHONIOENCODING=utf-8
V=${3:-conteudo2}
$PY $P/rodar.py arrastar "$2" | tee saida_conserto/arrastar-$2.log
if grep -q "NÃO" saida_conserto/arrastar-$2.log; then echo "PAREI: página que não conferiu"; exit 2; fi
$PY $P/rodar.py processar "$2" $V > saida_conserto/processar-$2.log
grep "a desenhar\|mosaicos: \[." saida_conserto/processar-$2.log
sh $P/fechar.sh pdf "$1" "$2" $V | grep -v "folha-..\.png"
