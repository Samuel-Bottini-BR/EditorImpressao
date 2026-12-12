"""Compara duas fotografias do PDF (fotografar_pdf.py): python comparar_pdf.py ANTES.json DEPOIS.json
Diz quantos casos existem nas duas, quantas paginas sairam identicas, e o nome de cada caso diferente."""
import json
import sys
from pathlib import Path

antes, depois = (json.loads(Path(a).read_text(encoding="utf-8")) for a in sys.argv[1:3])
juntos = [n for n in antes if n in depois]
sem_tempo = lambda v: {k: x for k, x in v.items() if k != "s"}
diferentes = [n for n in juntos if sem_tempo(antes[n]) != sem_tempo(depois[n])]
paginas = sum(len(antes[n].get("paginas", [])) for n in juntos)
print(f"casos nas duas: {len(juntos)} (antes {len(antes)}, depois {len(depois)}); paginas do PDF: {paginas}; "
      f"paginas do gabarito ou projetos: {len({n.rsplit(':', 1)[0] for n in juntos})}; "
      f"casos com erro (o mesmo erro nas duas): {sum('erro' in antes[n] for n in juntos)}")
print(f"DIFERENTES: {len(diferentes)}")
for n in diferentes:
    print("  ", n, sem_tempo(antes[n]), sem_tempo(depois[n]))
