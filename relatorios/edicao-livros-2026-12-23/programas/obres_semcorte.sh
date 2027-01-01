# semcorte.sh <nome> : espera o pedido andando acabar, desliga o corte, confere o livro e prepara a lista "Antes de processar" (para nela)
cd "D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao6"; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
R=relatorios/edicao-livros-2026-12-23/programas; Q=saida_edicao3c/piloto/pedidos
while ls $Q/*.andando >/dev/null 2>&1; do sleep 3; done
python $R/pedir.py $R/pedidos/b05_desligar_corte.py 900
echo 'esperar(4)
m=modal(); pr=J.projeto
escreva("modal",type(m).__name__ if m else None,"com corte:", [i+1 for i,x in enumerate(pr.paginas) if x.recorte is not None], "tiradas", [i+1 for i,x in enumerate(pr.paginas) if x.apagada],"em branco",[i+1 for i,x in enumerate(pr.paginas) if getattr(x,"em_branco",False)], pr.caminho_entrada)
escreva("conteudo", getattr(pr,"cortar_pelo_conteudo",None))' > saida_edicao3c/w.py
python $R/pedir.py saida_edicao3c/w.py
python $R/rodar.py avisos
python $R/rodar.py processar $1 semcorte
echo "FIM $(date +%T)"
