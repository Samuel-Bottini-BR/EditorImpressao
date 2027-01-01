# livro.sh <volume> "<tirar>" "<em branco>" "<pág nota y0 y1>" "<pág fac-símile y0 y1>" "<pág cabeçalho y0 y1>" ["páginas a mais na amostra"]
# abre, "Sim" ao fundo, compara os filtros em três pedaços, tira as páginas, e faz os três jeitos de cortar com a amostra; para na lista "Antes de processar" do sem corte
cd "D:\programas\EditorImpressao\.claude\worktrees\edicao-livros-3-continuacao6"; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
R=relatorios/edicao-livros-2026-12-23/programas; L=saida_edicao3c/leve; N=obres-$1; C=saida_edicao3c/conf
A=$(python - <<P
import re
t=open("saida_edicao3c/longe-$1.txt").read();f=set()
for s in "$2,$3".split(","):
    a,_,b=s.partition("-");f|=set(range(int(a),int(b or a)+1))
print(",".join(map(str,sorted(({int(x) for x in re.findall(r"\((\d+),",t)}|{int(x) for x in "$7".split(",") if x})-f))))
P
)
echo "INICIO $(date +%T) amostra $A"
python $R/rodar.py abrir $N.pdf $N fundo | cut -c1-300 | tee $C/$N-abrir.txt; grep -q PAREI $C/$N-abrir.txt && exit 2
python $R/pedir.py saida_edicao3c/v.py
for f in "$4" "$5" "$6"; do set -- "$1" "$2" "$3" "$4" "$5" "$6"; read p a b <<< "$f"; python $R/rodar.py filtros $p 0.05 $a 0.95 $b | grep filtros:; done
python $R/rodar.py tirar "$2" "$3" | tail -2
AM() { bash saida_edicao3c/leve.sh $N $1 "$A" > $C/$N-leve.txt; cat $C/$N-leve.txt; grep -q "NÃO TERMINOU" $C/$N-leve.txt && { echo PAREI-leve; exit 2; }
python - <<P
import fitz,collections
d=fitz.open("$L/$N-$1.pdf");c=collections.Counter((round(p.rect.width/72*2.54),round(p.rect.height/72*2.54)) for p in d);print("tamanhos $1:",c.most_common())
P
python saida_edicao3c/fios.py $L/$N-$1.pdf 1.9; python saida_edicao3c/amostra.py $L/$N-$1.pdf $L/$N-$1.json $C/$N-leve-$1 12 36
python $R/perdas.py D:/programas/EditorImpressao-arquivos/projetos-dos-livros/livros/$N.pdf $L/$N-$1.pdf $L/$N-$1.json $C/$N-perdas-$1 | head -4; }
echo "SEMPRE $(date +%T)"; python $R/rodar.py auto $N endireitar,cortar,limpar,margens --filtro=tirar_fundo --sem-conteudo || { echo PAREI-auto; exit 2; }
AM sempre
echo "CONTEUDO $(date +%T)"; python $R/rodar.py auto $N endireitar,cortar,limpar,margens --filtro=tirar_fundo || { echo PAREI-auto; exit 2; }
AM conteudo
echo "SEMCORTE $(date +%T)"; bash saida_edicao3c/semcorte.sh $N
AM semcorte
echo "ACABOU $(date +%T)"
