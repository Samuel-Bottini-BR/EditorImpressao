"""Escreve a lista "PDF=programa,..." do `rodar.py justo` a partir das páginas do PDF e do mapa da variante (continuação 5).
Uso: python pares_para_justo.py <nome>-<variante> <páginas do PDF separadas por vírgula>. Só lê saida_edicao3c/mapas/."""
import json
import sys

from lugares import RASCUNHO

mapa = json.loads((RASCUNHO / f"mapas/{sys.argv[1]}.json").read_text(encoding="utf-8"))
pares = []
for n in sys.argv[2].split(","):
    _, folha, metade = mapa[int(n) - 1]
    pares.append(f"{n}={2 * folha - 1 if metade == 'esquerda' else 2 * folha}")
print(",".join(pares))
