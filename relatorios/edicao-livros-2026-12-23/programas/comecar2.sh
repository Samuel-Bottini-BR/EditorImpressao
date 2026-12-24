#!/bin/sh
# Continuação 2 (24/12): o comecar.sh com a saída curta (só o fim de cada pedido e o resumo dos avisos).
# Uso: comecar2.sh <arquivo sem .pdf> <nome> [opções do Automático]
export PYTHONIOENCODING=utf-8
P=relatorios/edicao-livros-2026-12-23/programas
sh $P/comecar.sh "$@" > saida_edicao3b/$2-comecar.log 2>&1
grep -n "NÃO TERMINOU\|ERRO\|terminou:\|etapas ligadas\|folhas:" saida_edicao3b/$2-comecar.log | cut -c1-200
/d/programas/EditorImpressao/.venv/Scripts/python.exe $P/resumo_avisos.py
