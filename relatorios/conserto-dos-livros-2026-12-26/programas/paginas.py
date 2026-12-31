"""Página do PDF de hoje -> página do programa, pelo projeto (as tiradas não contam). Uso: python paginas.py <nome> "<págs do PDF, 3-7 vale>" [tiradas agora: págs do programa]
Também diz os ajustes do livro que importam ao conserto. Só lê (projeto.json)."""
import json, sys
from lugares import DADOS, COPIA_ANTES
p = json.loads((COPIA_ANTES / sys.argv[1] / "projeto.json").read_text(encoding="utf-8"))
ativas = [i + 1 for i, q in enumerate(p["paginas"]) if not q.get("apagada")]
ns = []
for x in sys.argv[2].split(","):
    a, _, b = x.strip().partition("-"); ns += range(int(a), int(b or a) + 1)
print("páginas do PDF:", len(ativas), "| do programa:", len(p["paginas"]), "| folhas:", len(p["folhas"]))
print("PROGRAMA", ",".join(str(ativas[n - 1]) for n in ns))
print("à mão:", [i + 1 for i, q in enumerate(p["paginas"]) if q.get("recorte") and not q.get("apagada")])
print({k: p.get(k) for k in ("dividir_folhas", "cortar_pelo_conteudo", "borda_preta", "borda_preta_ate", "borda_preta_fazer", "margens_iguais", "margens_mm", "margens_alinhamento", "filtro_padrao")})
