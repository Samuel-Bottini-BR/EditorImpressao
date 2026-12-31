#!/bin/sh
# As conferências dos revisores (skill editar-livros versão 3) no PDF que acabei de fazer, antes de gravar:
#   sh revisores/rodar.sh <arquivo do livro> <nome no programa> <variante>
# Escreve saida_edicao3c/revisores/<nome>/: sumiu.txt, junto.txt, repetidas.txt, beiradas.txt as folhas faltas-N.png (cada pedaço que faltou, em vermelho) e mao-N.png (as páginas
# cortadas à mão, com o que o corte tirou em vermelho). Só lê os PDFs (trabalha numa cópia).
P=relatorios/edicao-livros-2026-12-23/programas/revisores
PY="/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u"
F=/d/programas/EditorImpressao-arquivos/projetos-dos-livros
S=saida_edicao3c/revisores/$2
# a pasta de dados vem do lugares.py (30/12: estava escrita aqui e apontava para a do outro agente)
DADOS=$(cd $P/.. && /d/programas/EditorImpressao/.venv/Scripts/python.exe -B -c "import lugares; print(lugares.DADOS.as_posix())" | tr -d "\r")
export PYTHONIOENCODING=utf-8 REV_MAPA=saida_edicao3c/mapas/$2-$3.json REV_PROJETO=$DADOS/EditorImpressao/projetos/$2/projeto.json
mkdir -p $S; cp $F/livros/$1.pdf $S/o.pdf; cp $F/pdfs/$2-$3.pdf $S/e.pdf
$PY $P/perda_junto_do_texto.py $S > $S/junto.txt 2>&1 &
$PY $P/cortadas_a_mao.py $S $S > $S/mao.txt 2>&1 &
$PY $P/beiradas.py $S/e.pdf 15 > $S/beiradas.txt 2>&1 &
$PY $P/paginas_repetidas.py $S/e.pdf > $S/repetidas.txt 2>&1 &
$PY $P/o_que_sumiu.py $S 1.5 > $S/sumiu.txt 2>&1
wait
rm -f $S/faltas-*.png; $PY $P/ver_faltas.py $S
grep "sem encaixe" $S/junto.txt
echo "repetidas:"; cat $S/repetidas.txt; echo "beiradas (15 mm ou mais de tinta):"; cat $S/beiradas.txt; cat $S/mao.txt; ls $S/mao*.png
