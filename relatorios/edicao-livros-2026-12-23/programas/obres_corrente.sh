# corrente.sh <nome do PDF a fazer> <páginas esperadas> [vol seguinte e os argumentos do livro.sh]: faz o PDF sem corte, confere as páginas, volta ao começo e prepara o volume seguinte
N=$1; Q=$2; shift 2; P=relatorios/edicao-livros-2026-12-23/programas; F=D:/programas/EditorImpressao-arquivos/projetos-dos-livros/pdfs/$N-semcorte.pdf
python $P/rodar.py continuar $N semcorte > saida_edicao3c/proc-$N.log 2>&1
python - "$F" "$Q" <<'P' || { echo "PAREI: o PDF nao saiu com as paginas esperadas"; exit 2; }
import sys,fitz,os,time
d=fitz.open(sys.argv[1]);print(len(d),"páginas; feito há",round(time.time()-os.path.getmtime(sys.argv[1])),"s");sys.exit(0 if len(d)==int(sys.argv[2]) and time.time()-os.path.getmtime(sys.argv[1])<1200 else 1)
P
echo "PDF PRONTO $N"
[ -z "$1" ] && exit 0
python $P/rodar.py voltar 2>&1 | tail -3
bash saida_edicao3c/livro.sh "$@" > saida_edicao3c/livro-$1.log 2>&1; echo "FIM livro $1"
# volume 6, como foi chamado em 01/01: bash livro.sh 6 "1-8,401-404" "16,400" "109 0.75 0.9" "15 0.1 0.45" "11 0.1 0.5" "15,18,52,88,109,124,211,280,356"
# volume 7: bash livro.sh 7 "1-6,493-500" "12,14,488" e depois fundo.sh obres-7 "9"
