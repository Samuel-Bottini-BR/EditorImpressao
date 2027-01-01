# depois.sh <nome> <páginas> : as conferências de máquina do PDF sem corte
cd "D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao6"; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
B=D:/programas/EditorImpressao-arquivos/projetos-dos-livros; R=relatorios/edicao-livros-2026-12-23/programas; M=saida_edicao3c/mapas/$1-semcorte.json
python $R/conferir_tudo.py $B/livros/$1.pdf $B/pdfs/$1-semcorte.pdf $M $1 $2
echo "== risco da beirada"; python saida_edicao3c/fios.py $B/pdfs/$1-semcorte.pdf 0.5
echo "== letra mais clara"; python saida_edicao3c/claras.py $B/livros/$1.pdf $B/pdfs/$1-semcorte.pdf $M
echo ACABOU
