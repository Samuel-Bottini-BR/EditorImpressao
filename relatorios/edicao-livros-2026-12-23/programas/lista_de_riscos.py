"""A lista dos riscos que ficaram no PDF, pronta para o registro: cada página com o tamanho (cm) do risco em pé somado por
lado, e os deitados que ainda houver. D-1151: o risco em pé fica, mas todas as páginas com risco são listadas.
Uso: python lista_de_riscos.py <nome> [variante]   (lê `conf/<nome>-<variante>/medidas.json`, do conferir_livro.py; só lê)
"""
import json
import sys

from conferir_livro import MM
from lugares import CONF

nome, variante = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "conteudo")
dados = json.loads((CONF / f"{nome}-{variante}" / "medidas.json").read_text(encoding="utf-8"))
pe, deit = [], []
for d in dados:
    soma = sum(max(h, w) / MM / 10 for x, y, w, h, onde in d["restos"] if onde.startswith("em pé"))
    if soma:
        pe.append(f"{d['pag']} ({soma:.1f})".replace(".", ","))
    if any(onde.startswith("deitado") for *_, onde in d["restos"]):
        deit.append(d["pag"])
print(f"em pé em {len(pe)} páginas (página do PDF e cm): " + ", ".join(pe))
print("deitado:", deit or "nenhuma")
