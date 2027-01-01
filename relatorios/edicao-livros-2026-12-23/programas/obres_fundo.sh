# fundo.sh <nome> "<páginas em Original, com o fundo de volta>" : Filtro > Desfazer o tirar o fundo, só nelas; e diz o estado de todas as que ficaram fora do filtro do livro
cd "D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao6"; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8; R=relatorios/edicao-livros-2026-12-23/programas
echo "assert str(J.projeto.caminho_entrada).endswith('$1.pdf'); GUARDA['com_fundo']=[$2]" > saida_edicao3c/g.py; python $R/pedir.py saida_edicao3c/g.py; python $R/pedir.py $R/pedidos/q_desfazer_fundo.py
echo 'pr=J.projeto
escreva("fora do filtro do livro:",[(i+1,str(x.filtro),x.fundo_tirado) for i,x in enumerate(pr.paginas) if not x.apagada and (x.fundo_tirado is False)], "com corte:", [i+1 for i,x in enumerate(pr.paginas) if x.recorte is not None], "tiradas", sum(x.apagada for x in pr.paginas), pr.caminho_entrada)' > saida_edicao3c/w2.py
python $R/pedir.py saida_edicao3c/w2.py
