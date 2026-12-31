#!/bin/sh
# Continua, processa e confere de uma vez (26/12): fechar.sh pdf e, se ele não parou, as conferências dos revisores.
#   sh pdf_e_conferir.sh <arquivo do livro> <nome no programa> [variante, de fábrica conteudo]
P=relatorios/conserto-dos-livros-2026-12-26/programas
V=${3:-conteudo}
sh $P/fechar.sh pdf "$1" "$2" "$V" | grep -v "mosaico-0" || exit 2
grep -q "PAREI" saida_conserto/continuar-$2.log && exit 2
sh $P/revisores/rodar.sh "$1" "$2" "$V"
