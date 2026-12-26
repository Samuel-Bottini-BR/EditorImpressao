#!/bin/sh
# Os dois últimos passos de máquina de um livro, em sequência (continuação 3). Da pasta de anotações, com o piloto aberto:
#   sh fechar.sh preparar <nome> "<tirar>" "<em branco>" [opções do Automático]
#       tira e deixa em branco, faz os três jeitos de cortar e para na lista do "seguindo o conteúdo" (eu abro o mosaico)
#   sh fechar.sh pdf <arquivo do livro> <nome> [variante, de fábrica conteudo; conteudo2 depois do corte à mão] [so-medir: o PDF já está feito]
#       continua (só se eu já abri todas as páginas da lista); com o PDF feito, mede todas as páginas (conferir_livro.py),
#       compara os três jeitos (comparar_variantes.py) e monta os números impressos (numeros_mosaico.py, modo "cantos")
P=relatorios/edicao-livros-2026-12-23/programas
PY="/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u"
export PYTHONIOENCODING=utf-8
if [ "$1" = preparar ]; then
  shift; nome=$1; tirar=$2; branco=$3; shift 3
  $PY $P/rodar.py tirar "$tirar" "$branco" | grep -v "tirada=True\|em_branco=True" 
  $PY $P/rodar.py variantes "$nome" dividir,endireitar,cortar,limpar,margens "$@" > saida_edicao3b/variantes-$nome.log
  grep -n "respondi\|PAREI\|VARIANTES\|NÃO\|caixa dep\|frase:\|mosaicos" saida_edicao3b/variantes-$nome.log | tail -8 | cut -c1-500
else
  V=${4:-conteudo}
  if [ "$5" != so-medir ]; then $PY $P/rodar.py continuar "$3" $V > saida_edicao3b/continuar-$3.log
  if grep -q "PAREI" saida_edicao3b/continuar-$3.log; then grep "PAREI\|novas\|mosaicos" saida_edicao3b/continuar-$3.log; exit 2; fi; fi
  $PY $P/conferir_livro.py "$2" "$3" $V
  $PY $P/comparar_variantes.py "$3" | grep "págs"
  $PY $P/numeros_mosaico.py D:/programas/EditorImpressao-arquivos/projetos-dos-livros/pdfs/$3-$V.pdf saida_edicao3b/conf/$3-num cantos 0 1
fi
date
