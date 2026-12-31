# sh cont.sh <nome> <variante>: só começa com 3 GB livres (gerente, 30/12); processa; e olha o erros.log do programa.
# Falha escrita no erros.log durante o processamento = "PDF NÃO SERVE" (uma ferramenta pode ter falhado calada numa página).
P=relatorios/conserto-dos-livros-2026-12-26/programas
LOG="D:/programas/EditorImpressao-arquivos/projetos-dos-livros/dados/EditorImpressao/erros.log"
livre() { powershell.exe -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '\r'; }
for i in $(seq 1 180); do m=$(livre); [ "$m" -ge 3000 ] && break; [ $((i % 6)) = 1 ] && echo "$(date +%H:%M) memória $m MB, espero 3000"; sleep 15; done
[ "$m" -ge 3000 ] || { echo "PAREI: memória não chegou a 3000 MB em 45 minutos"; exit 2; }
echo "$(date +%H:%M:%S) começo; memória livre $m MB"
antes=$(stat -c %s "$LOG" 2>/dev/null || echo 0)
/d/programas/EditorImpressao/.venv/Scripts/python.exe -B -u $P/rodar.py continuar $1 $2 > saida_conserto/cont-$1-$2.txt 2>&1
grep -n "PAREI\|terminou:\|páginas no PDF\|novas\|destino:\|NÃO\|mosaicos" saida_conserto/cont-$1-$2.txt | cut -c1-600
depois=$(stat -c %s "$LOG" 2>/dev/null || echo 0)
echo "$(date +%H:%M:%S) fim; memória livre $(livre) MB; erros.log: $antes -> $depois bytes"
if [ "$antes" != "$depois" ]; then echo "PDF NÃO SERVE: o erros.log cresceu; fechar e reabrir o piloto (cada falha só é anotada uma vez por sessão) e processar de novo"; tail -c +$((antes + 1)) "$LOG" | tail -40; exit 3; fi
echo "erros.log sem nada novo: o PDF serve"
