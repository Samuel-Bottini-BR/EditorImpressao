# sh pc.sh <nome> <variante>: proc.sh e cont.sh de uma vez (rodar em segundo plano)
sh saida_conserto/proc.sh $1 $2 > saida_conserto/pp.txt; tail -1 saida_conserto/pp.txt | sed 's/PAREI/avisos/' | cut -c1-200; sh saida_conserto/cont.sh $1 $2
