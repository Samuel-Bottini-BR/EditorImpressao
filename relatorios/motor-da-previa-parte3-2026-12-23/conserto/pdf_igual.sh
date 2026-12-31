# PDF igual: as seis páginas de teste e um livro curto, no código de partida e no de agora, um de cada vez.
R="$(cygpath -m "$PWD")/relatorios/motor-da-previa-parte3-2026-12-23"; S=$R/_tmp/scratchpad
PY=D:/programas/EditorImpressao/.venv/Scripts/python.exe
export QT_QPA_FONTDIR="C:/Windows/Fonts" PYTHONIOENCODING=utf-8
cp -n "D:/programas/EditorImpressao-arquivos/TESTES EDITOR DE IMPRESSAO/LIVROS PARA TESTE/Sobre a Consolação da Filosofia - Severino Boécio.pdf" $S/livros/boecio.pdf
E3="Endireitar folhas tortas,Cortar as bordas,Limpar a folha"; G="$E3,Gravuras e fotos"
faz() { for q in antes agora; do
  c=$R/_tmp/antigo; [ $q = agora ] && c="$(cygpath -m "$PWD")"
  i=$(date +%s)
  CONF_CODIGO="$c" CONF_DADOS="$S/pdfigual/$q-$1" "$PY" $R/conferencia-parte3/pdf_igual.py $S/livros/$1.pdf "$2" "$3" $S/pdfigual/$1-$q.json 2> $S/pdfigual/$1-$q.err
  echo "$1 $q codigo de saida $? $(( $(date +%s)-i )) s"; done; }
faz palatino_p066 "$G" "Preto e branco"
faz palatino_p067 "$G" "Preto e branco"
faz graduale_p221 "$G" "Preto e branco"
faz siebmacher_p009 "$G,Margens iguais" "Mágico pro"
faz marial_p007 "$E3" "Mágico pro"
faz escola_p035 "$G" "Mágico pro"
faz boecio "$G" "Mágico pro"
