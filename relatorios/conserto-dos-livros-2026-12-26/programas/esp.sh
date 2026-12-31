# sh esp.sh <id da tarefa>: espera (até ~165 s) o cont.sh/proc.sh/arrastar.sh que está em segundo plano e mostra o fim
O="C:/Users/fotog/AppData/Local/Temp/claude/b9ca076ad002e817/45013096-325e-43b2-9255-3c95f2e579ac/tasks/$1.output"
for i in $(seq 1 33); do grep -q "erros.log sem\|PAREI: mem\|NÃO SERVE\|exited with code\|sem janela" "$O" && break; sleep 5; done; tail -${2:-4} "$O" | cut -c1-700
