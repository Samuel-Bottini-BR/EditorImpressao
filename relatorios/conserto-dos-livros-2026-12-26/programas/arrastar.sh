P=relatorios/conserto-dos-livros-2026-12-26/programas
/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u $P/rodar.py arrastar $1 > saida_conserto/arrastar-$1.txt 2>&1; grep -v "^$" saida_conserto/arrastar-$1.txt | head -20
