# O tempo do caminho inteiro do Boécio (Automático, "Todas as páginas" até o fim e o PDF), alternado, invertendo quem vem primeiro.
R="$(cygpath -m "$PWD")/relatorios/motor-da-previa-parte3-2026-12-23"; S=$R/_tmp/scratchpad
export QT_QPA_FONTDIR="C:/Windows/Fonts" PYTHONIOENCODING=utf-8
n=0; for q in agora antes antes agora agora antes; do n=$((n+1))
  c=$R/_tmp/antigo; [ $q = agora ] && c="$(cygpath -m "$PWD")"; i=$(date +%s)
  CONF_CODIGO="$c" CONF_DADOS="$S/pdfigual/t$n-$q" D:/programas/EditorImpressao/.venv/Scripts/python.exe $R/conferencia-parte3/pdf_igual.py $S/livros/boecio.pdf "Endireitar folhas tortas,Cortar as bordas,Limpar a folha,Gravuras e fotos" "Mágico pro" $S/pdfigual/t$n-$q.json 2>/dev/null
  echo "$q codigo $? $(( $(date +%s)-i )) s"; done; echo fim
