# leve.sh <nome> <variante> "<páginas do programa, separadas por vírgula>" : amostra leve do jeito de cortar que está no projeto, e mosaico
cd "D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao6"; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
R=relatorios/edicao-livros-2026-12-23/programas
echo "assert str(J.projeto.caminho_entrada).endswith('$1.pdf'); GUARDA['nome']='$1'; GUARDA['variante']='$2'; GUARDA['leve_so']=[$3]" > saida_edicao3c/g.py
python $R/pedir.py saida_edicao3c/g.py; python $R/pedir.py $R/pedidos/q_leve.py
