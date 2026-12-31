# sh proc.sh <nome> <variante>: pede o processamento e mostra só o essencial
P=relatorios/conserto-dos-livros-2026-12-26/programas
/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u $P/rodar.py processar $1 $2 > saida_conserto/proc-$1-$2.txt 2>&1
grep -n "frase\|desenhar\|mosaicos\|PAREI\|sem janela\|NÃO" saida_conserto/proc-$1-$2.txt | cut -c1-700
